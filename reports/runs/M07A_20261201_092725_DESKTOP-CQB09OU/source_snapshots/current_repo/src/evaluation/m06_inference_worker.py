"""
src/evaluation/m06_inference_worker.py

Isolated per-environment frozen-model readiness, clean-parity, and
corruption-inference worker for M06. Never loads the full raw CSV or test rows.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _array_sha256(arr: np.ndarray) -> str:
    c_arr = np.ascontiguousarray(arr)
    header = f"{c_arr.shape}|{c_arr.dtype.str}|".encode("utf-8")
    return hashlib.sha256(header + c_arr.tobytes()).hexdigest().upper()


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def _gpu_stats() -> Tuple[Optional[float], Optional[float]]:
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.synchronize()
            return (
                round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3),
                round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3),
            )
    except Exception:
        pass
    return None, None


def _get_artifact_spec(model_id: str) -> Dict[str, Any]:
    m05c_art = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "refit" / "artifacts"
    m05c_val = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "post_hpo_validation"
    m04a_dir = REPO_ROOT / "reports" / "runs" / "M04A_20261126_145808_DESKTOP-CQB09OU"
    m04b_dir = REPO_ROOT / "reports" / "runs" / "M04B_20261127_164911_DESKTOP-CQB09OU"

    if model_id in {"ML01", "ML02", "ML04", "ML05", "ML06", "DL03", "SG06", "RF01", "RF02"}:
        return {
            "source_run": "M05C",
            "kind": "pickle_estimator",
            "artifact_path": m05c_art / f"{model_id}_m05c_final.pkl",
            "config_path": m05c_val / model_id / "frozen_config.json",
            "is_3d": model_id == "SG06",
            "device": "cuda:0" if model_id == "DL03" else "cpu",
        }
    if model_id in {"DL02", "RF05"}:
        return {
            "source_run": "M05C",
            "kind": "metadata_only_missing_weights",
            "artifact_path": m05c_art / f"{model_id}_m05c_final_meta.json",
            "config_path": m05c_val / model_id / "frozen_config.json",
            "is_3d": model_id == "RF05",
            "device": "cuda:0",
        }
    if model_id == "FM03":
        return {
            "source_run": "M05C",
            "kind": "foundation_tabicl",
            "artifact_path": m05c_art / "FM03_m05c_context_meta.json",
            "config_path": m05c_val / "FM03" / "frozen_config.json",
            "is_3d": False,
            "device": "cuda:0 (offload=cpu)",
        }
    if model_id == "FM04":
        return {
            "source_run": "M04B",
            "kind": "foundation_tabdpt",
            "artifact_path": m04b_dir / "artifacts" / "FM04_M04B_FM04_scientific_v1_s42_recovery1_context_meta.json",
            "config_path": m04b_dir / "attempts" / "M04B_FM04_scientific_v1_s42_recovery1" / "scientific_v1_config.json",
            "is_3d": False,
            "device": "cuda:0",
        }
    if model_id == "DL05":
        return {
            "source_run": "M04A",
            "kind": "pytorch_tabm_pt",
            "artifact_path": m04a_dir / "artifacts" / "DL05_M04A_DL05_scientific_v1_s42.pt",
            "config_path": m04a_dir / "attempts" / "M04A_DL05_scientific_v1_s42" / "scientific_v1_config.json",
            "is_3d": False,
            "device": "cuda:0",
        }
    if model_id == "DL04":
        return {
            "source_run": "M04A",
            "kind": "pytorch_tabr_pt",
            "artifact_path": m04a_dir / "artifacts" / "DL04_M04A_DL04_scientific_v1_s42.pt",
            "config_path": m04a_dir / "attempts" / "M04A_DL04_scientific_v1_s42" / "scientific_v1_config.json",
            "is_3d": False,
            "device": "cpu (faiss-cpu)",
        }
    if model_id == "SG04":
        return {
            "source_run": "M04A",
            "kind": "pickle_estimator",
            "artifact_path": m04a_dir / "artifacts" / "SG04_M04A_SG04_scientific_v1_s42.pkl",
            "config_path": m04a_dir / "attempts" / "M04A_SG04_scientific_v1_s42" / "scientific_v1_config.json",
            "is_3d": True,
            "device": "cpu (native Windows TF)",
        }
    raise ValueError(f"Unsupported M06 worker model_id: {model_id}")


class LoadedModelBundle:
    """Immutable loaded model / reconstructed foundation context for M06 inference."""

    def __init__(self, model_id: str, spec: Dict[str, Any], ctx_npz_path: Path):
        self.model_id = model_id
        self.spec = spec
        self.cfg = json.loads(spec["config_path"].read_text(encoding="utf-8"))
        self.load_sec = 0.0
        self.context_sec = 0.0
        self.effective_params: Dict[str, Any] = {}
        self.preprocessing_state: Dict[str, Any] = {}
        self.target_transform: Dict[str, Any] = {"type": "identity_micrometers"}
        self.state_fingerprint: str = ""

        kind = spec["kind"]
        art_path: Path = spec["artifact_path"]

        if kind == "pickle_estimator":
            t0 = time.perf_counter()
            with art_path.open("rb") as f:
                self.est = pickle.load(f)
            self.load_sec = time.perf_counter() - t0
            self.state_fingerprint = _sha256_file(art_path)
            if hasattr(self.est, "get_params"):
                raw_p = self.est.get_params(deep=False)
                self.effective_params = {str(k): str(v) for k, v in raw_p.items()}
            self.effective_params["estimator_class"] = type(self.est).__name__
            if model_id == "RF01" and hasattr(self.est, "constant_"):
                self.effective_params["constant_"] = float(np.asarray(self.est.constant_).ravel()[0])
            if model_id == "RF02":
                self.preprocessing_state = {"pipeline_steps": [type(s).__name__ for _, s in getattr(self.est, "steps", [])]}

        elif kind == "pytorch_tabm_pt":
            import torch
            import tabm
            t0 = time.perf_counter()
            ckpt = torch.load(art_path, map_location="cpu", weights_only=False)
            model = tabm.TabM.make(
                n_num_features=int(self.cfg.get("n_num_features", 501)),
                k=int(self.cfg.get("k_ensemble_size", 8)),
                d_out=int(self.cfg.get("d_out", 1)),
                n_blocks=2,
                d_block=128,
            )
            model.load_state_dict(ckpt["state_dict"])
            device = "cuda:0" if torch.cuda.is_available() else "cpu"
            model = model.to(device)
            model.eval()
            self.load_sec = time.perf_counter() - t0
            self.model = model
            self.device = device
            self.x_mean = np.asarray(ckpt["x_mean"], dtype=np.float32)
            self.x_std = np.asarray(ckpt["x_std"], dtype=np.float32)
            self.y_mean = float(ckpt["y_mean"])
            self.y_std = float(ckpt["y_std"])
            self.state_fingerprint = _sha256_file(art_path)
            self.effective_params = {
                "class": "tabm.TabM",
                "k": int(self.cfg.get("k_ensemble_size", 8)),
                "best_epoch": int(ckpt.get("best_epoch", -1)),
                "param_count": int(sum(p.numel() for p in model.parameters())),
                "eval_mode": not model.training,
            }
            self.preprocessing_state = {"type": "train_only_zscore", "x_mean_shape": list(self.x_mean.shape)}
            self.target_transform = {"type": "zscore_unscale", "y_mean": self.y_mean, "y_std": self.y_std}

        elif kind == "pytorch_tabr_pt":
            import torch
            tabr_root = REPO_ROOT / "data" / "external" / "tabular-dl-tabr"
            os.environ.setdefault("PROJECT_DIR", str(tabr_root))
            if str(tabr_root) not in sys.path:
                sys.path.insert(0, str(tabr_root))
            from bin.tabr import Model  # type: ignore

            t0 = time.perf_counter()
            ckpt = torch.load(art_path, map_location="cpu", weights_only=False)
            model = Model(
                n_num_features=501,
                n_bin_features=0,
                cat_cardinalities=[],
                n_classes=None,
                num_embeddings=None,
                d_main=int(self.cfg.get("d_main", 64)),
                d_multiplier=float(self.cfg.get("d_multiplier", 2.0)),
                encoder_n_blocks=int(self.cfg.get("encoder_n_blocks", 1)),
                predictor_n_blocks=int(self.cfg.get("predictor_n_blocks", 1)),
                mixer_normalization="auto",
                context_dropout=0.1,
                dropout0=0.1,
                dropout1="dropout0",
                normalization="LayerNorm",
                activation="ReLU",
            ).to("cpu")
            model.load_state_dict(ckpt["state_dict"])
            model.eval()
            self.load_sec = time.perf_counter() - t0

            t_ctx0 = time.perf_counter()
            ctx_data = np.load(ctx_npz_path)
            X_tr_in = ctx_data["X_tr_in"].astype(np.float32)
            y_tr_in = ctx_data["y_tr_in"].astype(np.float64)
            self.x_mean = np.asarray(ckpt["x_mean"], dtype=np.float32)
            self.x_std = np.asarray(ckpt["x_std"], dtype=np.float32)
            self.y_mean = float(ckpt["y_mean"])
            self.y_std = float(ckpt["y_std"])
            self.xt_n = torch.from_numpy(((X_tr_in - self.x_mean) / self.x_std).astype(np.float32))
            self.yt_n = torch.from_numpy(((y_tr_in - self.y_mean) / self.y_std).astype(np.float32))
            self.context_sec = time.perf_counter() - t_ctx0

            self.model = model
            self.ctx_size = int(self.cfg.get("context_size", 32))
            self.bs = int(self.cfg.get("batch_size", 64))
            self.state_fingerprint = _sha256_file(art_path)
            self.effective_params = {
                "class": "bin.tabr.Model",
                "d_main": int(self.cfg.get("d_main", 64)),
                "context_size": self.ctx_size,
                "candidate_rows": int(X_tr_in.shape[0]),
                "param_count": int(sum(p.numel() for p in model.parameters())),
                "eval_mode": not model.training,
            }
            self.preprocessing_state = {"type": "train_only_zscore", "candidate_rows": int(X_tr_in.shape[0])}
            self.target_transform = {"type": "zscore_unscale", "y_mean": self.y_mean, "y_std": self.y_std}

        elif kind == "foundation_tabicl":
            import torch
            from tabicl import TabICLRegressor
            if torch.cuda.is_available():
                torch.cuda.init()
                torch.cuda.reset_peak_memory_stats(0)
            t0 = time.perf_counter()
            est = TabICLRegressor(**self.cfg)
            self.load_sec = time.perf_counter() - t0
            t_ctx0 = time.perf_counter()
            ctx_data = np.load(ctx_npz_path)
            X_tr_full = ctx_data["X_tr_full"].astype(np.float32)
            y_tr_full = ctx_data["y_tr_full"].astype(np.float64)
            est.fit(X_tr_full, y_tr_full)
            if torch.cuda.is_available():
                torch.cuda.synchronize()
            self.context_sec = time.perf_counter() - t_ctx0
            self.est = est
            self.state_fingerprint = _array_sha256(X_tr_full)
            self.effective_params = {str(k): str(v) for k, v in est.get_params(deep=False).items()}
            self.effective_params["context_rows"] = int(X_tr_full.shape[0])

        elif kind == "foundation_tabdpt":
            import torch
            from tabdpt import TabDPTRegressor
            if torch.cuda.is_available():
                torch.cuda.init()
                torch.cuda.reset_peak_memory_stats(0)
            t0 = time.perf_counter()
            est = TabDPTRegressor(
                normalizer=self.cfg.get("normalizer", "standard"),
                feature_reduction=self.cfg.get("feature_reduction", "pca"),
                context_reduction=self.cfg.get("context_reduction", "retrieval"),
                use_flash=bool(self.cfg.get("use_flash", False)),
                compile=bool(self.cfg.get("compile", False)),
                verbose=False,
            )
            self.load_sec = time.perf_counter() - t0
            t_ctx0 = time.perf_counter()
            ctx_data = np.load(ctx_npz_path)
            X_tr_full = ctx_data["X_tr_full"].astype(np.float32)
            y_tr_full = ctx_data["y_tr_full"].astype(np.float64)
            est.fit(X_tr_full, y_tr_full)
            if torch.cuda.is_available():
                torch.cuda.synchronize()
            self.context_sec = time.perf_counter() - t_ctx0
            self.est = est
            self.state_fingerprint = _array_sha256(X_tr_full)
            self.effective_params = {
                "class": "TabDPTRegressor",
                "normalizer": self.cfg.get("normalizer", "standard"),
                "feature_reduction": self.cfg.get("feature_reduction", "pca"),
                "context_reduction": self.cfg.get("context_reduction", "retrieval"),
                "n_ensembles": int(self.cfg.get("n_ensembles", 8)),
                "context_size": int(self.cfg.get("context_size", 2048)),
                "batch_size": int(self.cfg.get("batch_size", 128)),
                "seed": int(self.cfg.get("seed", 42)),
                "context_rows": int(X_tr_full.shape[0]),
            }

    def predict(self, X: np.ndarray) -> np.ndarray:
        kind = self.spec["kind"]
        X_in = np.asarray(X, dtype=np.float32)
        if kind == "pickle_estimator":
            if self.spec["is_3d"]:
                X_in = X_in[:, None, :]
            return np.asarray(self.est.predict(X_in), dtype=np.float64).reshape(-1)
        if kind == "pytorch_tabm_pt":
            import torch
            bs = int(self.cfg.get("batch_size", 128))
            xn = torch.from_numpy(((X_in - self.x_mean) / self.x_std).astype(np.float32))
            preds = []
            self.model.eval()
            with torch.no_grad():
                for i in range(0, xn.shape[0], bs):
                    xb = xn[i : i + bs].to(self.device)
                    out = self.model(xb, None).mean(dim=1).squeeze(-1)
                    preds.append(out.cpu().numpy())
            return np.concatenate(preds, axis=0).astype(np.float64) * self.y_std + self.y_mean
        if kind == "pytorch_tabr_pt":
            import torch
            xn = torch.from_numpy(((X_in - self.x_mean) / self.x_std).astype(np.float32))
            preds = []
            self.model.eval()
            with torch.no_grad():
                for i in range(0, xn.shape[0], self.bs):
                    xb = xn[i : i + self.bs]
                    out = self.model(
                        x_={"num": xb},
                        y=None,
                        candidate_x_={"num": self.xt_n},
                        candidate_y=self.yt_n,
                        context_size=self.ctx_size,
                        is_train=False,
                    ).squeeze(-1)
                    preds.append(out.numpy())
            return np.concatenate(preds, axis=0).astype(np.float64) * self.y_std + self.y_mean
        if kind == "foundation_tabicl":
            return np.asarray(self.est.predict(X_in), dtype=np.float64).reshape(-1)
        if kind == "foundation_tabdpt":
            return np.asarray(
                self.est.predict(
                    X_in,
                    n_ensembles=int(self.cfg.get("n_ensembles", 8)),
                    context_size=int(self.cfg.get("context_size", 2048)),
                    batch_size=int(self.cfg.get("batch_size", 128)),
                    seed=int(self.cfg.get("seed", 42)),
                ),
                dtype=np.float64,
            ).reshape(-1)
        raise RuntimeError(f"Cannot predict for kind={kind}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--mode", required=True, choices=["readiness_and_parity", "run_conditions"])
    parser.add_argument("--conditions", default="")
    args = parser.parse_args()

    run_dir = Path(args.run_dir)
    mid = args.model_id
    spec = _get_artifact_spec(mid)
    art_path: Path = spec["artifact_path"]

    if spec["kind"] == "metadata_only_missing_weights":
        out = {
            "model_id": mid,
            "source_run": spec["source_run"],
            "artifact_path": str(art_path),
            "artifact_exists": art_path.exists(),
            "artifact_size_bytes": art_path.stat().st_size if art_path.exists() else 0,
            "artifact_sha256": _sha256_file(art_path) if art_path.exists() else "",
            "readiness_status": "BLOCKED_ARTIFACT_MISSING",
            "reason": f"Only metadata JSON ({art_path.name}, {art_path.stat().st_size} B) exists; fitted PyTorch state_dict weights were not persisted during M05C final refit.",
        }
        _atomic_write_json(run_dir / "artifact_readiness" / f"{mid}_worker_readiness.json", out)
        print(json.dumps(out))
        return

    ctx_npz = run_dir / "authorized_corruptions" / "m06_train_context_only.npz"
    val_npz = run_dir / "authorized_corruptions" / "m06_val_only.npz"
    fps = json.loads((run_dir / "perturbation_audit" / "M06_CORRUPTION_FINGERPRINTS.json").read_text(encoding="utf-8"))

    bundle = LoadedModelBundle(mid, spec, ctx_npz)

    if args.mode == "readiness_and_parity":
        rng = np.random.default_rng(42)
        X_syn = rng.uniform(0.0, 255.0, size=(16, 501)).astype(np.float32)
        y_syn = bundle.predict(X_syn)
        syn_ok = (y_syn.shape == (16,)) and bool(np.isfinite(y_syn).all())

        X_clean = np.load(val_npz)["X_val"].astype(np.float32)
        assert _array_sha256(X_clean) == fps["CLEAN"]["condition_sha256"]
        t_p0 = time.perf_counter()
        y_clean = bundle.predict(X_clean)
        pred_sec = time.perf_counter() - t_p0
        assert y_clean.shape == (3060,) and bool(np.isfinite(y_clean).all())
        pa, pr = _gpu_stats()

        np.savez(run_dir / "clean_parity" / f"{mid}_clean_pred.npz", y_pred_raw=y_clean)
        out = {
            "model_id": mid,
            "source_run": spec["source_run"],
            "artifact_path": str(art_path),
            "artifact_exists": True,
            "artifact_size_bytes": art_path.stat().st_size,
            "artifact_sha256": _sha256_file(art_path),
            "state_fingerprint": bundle.state_fingerprint,
            "synthetic_ok": syn_ok,
            "synthetic_shape": list(y_syn.shape),
            "load_sec": round(bundle.load_sec, 4),
            "context_sec": round(bundle.context_sec, 4),
            "clean_predict_sec": round(pred_sec, 4),
            "device": spec["device"],
            "peak_cuda_alloc_mb": pa,
            "peak_cuda_res_mb": pr,
            "effective_params": bundle.effective_params,
            "preprocessing_state": bundle.preprocessing_state,
            "target_transform": bundle.target_transform,
            "readiness_status": "READY_EXACT_CONTEXT_RECONSTRUCTION" if "foundation" in spec["kind"] or "tabr" in spec["kind"] else "READY_EXACT_RELOAD",
        }
        _atomic_write_json(run_dir / "artifact_readiness" / f"{mid}_worker_readiness.json", out)
        print(json.dumps({"model_id": mid, "readiness_status": out["readiness_status"], "clean_predict_sec": out["clean_predict_sec"]}))
        return

    # mode == run_conditions (warm immutable model reuse)
    conds = [c.strip() for c in args.conditions.split(",") if c.strip()]
    results = []
    for cid in conds:
        att_dir = run_dir / "inference" / mid / cid / "attempt_001"
        if (att_dir / "worker_result.json").exists():
            results.append({"condition_id": cid, "status": "SKIPPED_ALREADY_COMPLETE"})
            continue
        att_dir.mkdir(parents=True, exist_ok=True)
        arr_npz = np.load(run_dir / "authorized_corruptions" / f"{cid}.npz")
        X_cond = arr_npz["X"].astype(np.float32)
        actual_csha = _array_sha256(X_cond)
        expected_csha = fps[cid]["condition_sha256"]
        if actual_csha != expected_csha:
            raise RuntimeError(f"Condition hash mismatch for {cid}: {actual_csha} != {expected_csha}")

        t_p0 = time.perf_counter()
        y_pred = bundle.predict(X_cond)
        pred_sec = time.perf_counter() - t_p0
        if y_pred.shape != (3060,) or not bool(np.isfinite(y_pred).all()):
            raise RuntimeError(f"Invalid prediction output for {mid} {cid}")
        pa, pr = _gpu_stats()

        pred_file = att_dir / "predictions.npz"
        np.savez(pred_file, y_pred_raw=y_pred)
        wres = {
            "status": "COMPLETE",
            "model_id": mid,
            "condition_id": cid,
            "condition_sha256": actual_csha,
            "artifact_sha256": _sha256_file(art_path),
            "state_fingerprint": bundle.state_fingerprint,
            "execution_mode": "WARM_IMMUTABLE_REUSE" if len(conds) > 1 else "COLD_LOAD",
            "load_sec": round(bundle.load_sec, 4),
            "context_sec": round(bundle.context_sec, 4),
            "predict_sec": round(pred_sec, 4),
            "device": spec["device"],
            "peak_cuda_alloc_mb": pa,
            "peak_cuda_res_mb": pr,
        }
        _atomic_write_json(att_dir / "worker_result.json", wres)
        results.append({"condition_id": cid, "status": "COMPLETE", "predict_sec": wres["predict_sec"]})
    print(json.dumps({"model_id": mid, "completed": len(results), "results": results}))


if __name__ == "__main__":
    main()
