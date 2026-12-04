"""Isolated M08B2 Fitting, Persistence, Reload & Label-Free Inference Worker (ML01, DL03, HY03_SINGLE_RAW, SG06)."""

from __future__ import annotations

import argparse
import datetime as dt
import gc
import hashlib
import json
from pathlib import Path
import pickle
import sys
import time
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m07a_representations import apply_representation


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _wait_and_verify_g08_token(handshake_path: Path, spec: Dict[str, Any], timeout_sec: float = 300.0) -> str:
    t0 = time.monotonic()
    while (time.monotonic() - t0) < timeout_sec:
        if handshake_path.is_file():
            tok = json.loads(handshake_path.read_text(encoding="utf-8"))
            tok_copy = {k: v for k, v in tok.items() if k != "token_sha256"}
            exp_sha = hashlib.sha256(json.dumps(tok_copy, sort_keys=True).encode("utf-8")).hexdigest()
            if tok.get("token_sha256") != exp_sha:
                raise ValueError("G08 continuation token SHA-256 mismatch!")
            if (
                tok.get("run_id") != spec["run_id"]
                or tok.get("attempt_id") != spec["attempt_id"]
                or tok.get("pipeline_id") != spec["pipeline_id"]
                or int(tok.get("fold_id", -1)) != int(spec["fold_id"])
                or tok.get("heldout_series") != spec["heldout_series"]
            ):
                raise ValueError("G08 continuation token identity mismatch!")
            dec = str(tok.get("decision", "")).upper()
            if dec in ("PROCEED", "ABORT"):
                return dec
        time.sleep(0.1)
    raise TimeoutError(f"Timed out waiting for G08 handshake at {handshake_path}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    attempt_dir = Path(spec["attempt_dir"])
    attempt_dir.mkdir(parents=True, exist_ok=True)
    events: List[Dict[str, Any]] = []

    def _ev(name: str, detail: str = "") -> None:
        events.append({"event": name, "utc": dt.datetime.now(dt.timezone.utc).isoformat(), "detail": detail})
        (attempt_dir / "worker_events.json").write_text(json.dumps(events, indent=2), encoding="utf-8")

    model_id = spec["model_id"]
    rep = spec["representation"]
    aug = spec["augmentation"]
    cfg = dict(spec["config"])
    artifact_path = Path(spec["artifact_path"])
    artifact_path.parent.mkdir(parents=True, exist_ok=True)

    with np.load(spec["fit_npz_path"]) as tr_npz:
        if aug == "AU00":
            X_raw = np.ascontiguousarray(tr_npz["X_tr_clean"], dtype=np.float32)
            y_tr = np.ascontiguousarray(tr_npz["y_tr_clean"], dtype=np.float64)
        else:
            X_raw = np.ascontiguousarray(tr_npz["X_tr_full"], dtype=np.float32)
            y_tr = np.ascontiguousarray(tr_npz["y_tr_full"], dtype=np.float64)

    if array_sha256(X_raw) != spec["expected_fit_x_sha256"]:
        raise ValueError("Fitting X SHA-256 mismatch")
    if array_sha256(y_tr) != spec["expected_fit_y_sha256"]:
        raise ValueError("Fitting y SHA-256 mismatch")

    with np.load(spec["probe_npz_path"]) as pr_npz:
        X_probe_raw = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
        synth_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)
    if array_sha256(X_probe_raw) != spec["expected_probe_sha256"]:
        raise ValueError("Synthetic probe SHA-256 mismatch")

    t0 = time.monotonic()
    actual_epochs = None
    optimizer_steps = None
    trainable_params = None
    pooling_buffer_verified = None
    standardizer_verified = None
    peak_cuda_alloc_mb = None
    peak_cuda_reserved_mb = None
    device_used = "cpu"

    if model_id == "ML01":
        from sklearn.ensemble import ExtraTreesRegressor
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = ExtraTreesRegressor(**cfg)
        _ev("FIT_STARTED")
        est.fit(X_feat, y_tr)
        _ev("FIT_RETURNED")
        _ev("PROBE_CALL_STARTED", "orig")
        pred_orig = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "orig")
        pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_orig}).to_csv(attempt_dir / "probe_orig.csv", index=False, float_format="%.17g")
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)
        _ev("ARTIFACT_SAVE_COMPLETED")
        del est
        gc.collect()

        _ev("LOAD_STARTED")
        with artifact_path.open("rb") as f:
            est_rel = pickle.load(f)
        _ev("LOAD_RETURNED")
        _ev("LOADED_STATE_VERIFIED")
        _ev("PROBE_CALL_STARTED", "reload")
        pred_rel = np.asarray(est_rel.predict(X_probe), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "reload")
        predict_fn = lambda X_in: np.asarray(est_rel.predict(apply_representation(X_in, rep)), dtype=np.float64).reshape(-1)

    elif model_id == "DL03":
        import torch
        from pytabkit import RealMLP_TD_Regressor
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA required for DL03")
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)
        device_used = str(cfg.get("device", "cuda:0"))
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = RealMLP_TD_Regressor(**cfg)
        _ev("FIT_STARTED")
        est.fit(X_feat, y_tr)
        torch.cuda.synchronize()
        _ev("FIT_RETURNED")
        actual_epochs = int(cfg.get("n_epochs", 140))
        _ev("PROBE_CALL_STARTED", "orig")
        pred_orig = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        torch.cuda.synchronize()
        _ev("PROBE_CALL_COMPLETED", "orig")
        pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_orig}).to_csv(attempt_dir / "probe_orig.csv", index=False, float_format="%.17g")
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)
        _ev("ARTIFACT_SAVE_COMPLETED")
        del est
        gc.collect()
        torch.cuda.empty_cache()

        _ev("LOAD_STARTED")
        with artifact_path.open("rb") as f:
            est_rel = pickle.load(f)
        _ev("LOAD_RETURNED")
        _ev("LOADED_STATE_VERIFIED")
        _ev("PROBE_CALL_STARTED", "reload")
        pred_rel = np.asarray(est_rel.predict(X_probe), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "reload")
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
        peak_cuda_reserved_mb = float(torch.cuda.max_memory_reserved(0) / (1024 ** 2))
        predict_fn = lambda X_in: np.asarray(est_rel.predict(apply_representation(X_in, rep)), dtype=np.float64).reshape(-1)

    elif model_id == "HY03_SINGLE_RAW":
        import torch
        from src.evaluation.m07c_hy03_persistence import predict_profiles_um
        from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact
        from src.evaluation.m07c_hy03_training_v1_1 import train_hy03_v11_fixed_epochs
        from src.evaluation.m08b2_hy03_adapter import load_and_verify_hy03

        if not torch.cuda.is_available():
            raise RuntimeError("CUDA required for HY03")
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)
        device = torch.device("cuda:0")
        device_used = "cuda:0"
        variant_id = str(cfg["variant"])
        epochs = int(cfg["epochs"])
        bs = int(cfg.get("batch_size", 128))

        _ev("FIT_STARTED")
        model, std, _hist, meta = train_hy03_v11_fixed_epochs(
            X_raw, y_tr, variant_id,
            epochs=epochs, batch_size=bs,
            lr=float(cfg.get("lr", 0.001)), weight_decay=float(cfg.get("weight_decay", 0.0001)),
            seed=int(cfg.get("seed", 42)), device=device,
        )
        _ev("FIT_RETURNED")
        actual_epochs = epochs
        optimizer_steps = int(np.ceil(len(y_tr) / bs) * epochs)

        _ev("PROBE_CALL_STARTED", "orig")
        pred_orig, _ = predict_profiles_um(model, X_probe_raw, variant_id, std, device=device)
        pred_orig = np.asarray(pred_orig, dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "orig")
        pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_orig}).to_csv(attempt_dir / "probe_orig.csv", index=False, float_format="%.17g")

        save_hy03_v11_artifact(artifact_path, model, std, {"variant_id": variant_id, "epochs": epochs, **meta})
        _ev("ARTIFACT_SAVE_COMPLETED")
        del model
        gc.collect()
        torch.cuda.empty_cache()

        exp_mu = float(np.mean(y_tr))
        exp_std = float(np.std(y_tr, ddof=0))
        _ev("LOAD_STARTED")
        model_rel, std_rel, _meta_rel, vinfo = load_and_verify_hy03(
            artifact_path, variant_id=variant_id, device=device, expected_mu_train=exp_mu, expected_std_train=exp_std
        )
        _ev("LOAD_RETURNED")
        _ev("LOADED_STATE_VERIFIED", vinfo["loaded_state_fingerprint"][:16])
        trainable_params = vinfo["trainable_params"]
        pooling_buffer_verified = vinfo["pooling_buffer_verified"]
        standardizer_verified = vinfo["standardizer_verified"]

        _ev("PROBE_CALL_STARTED", "reload")
        pred_rel, _ = predict_profiles_um(model_rel, X_probe_raw, variant_id, std_rel, device=device)
        pred_rel = np.asarray(pred_rel, dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "reload")
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
        peak_cuda_reserved_mb = float(torch.cuda.max_memory_reserved(0) / (1024 ** 2))
        predict_fn = lambda X_in: np.asarray(predict_profiles_um(model_rel, X_in, variant_id, std_rel, device=device)[0], dtype=np.float64).reshape(-1)

    elif model_id == "SG06":
        from aeon.regression.convolution_based import MultiRocketHydraRegressor
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = MultiRocketHydraRegressor(**cfg)
        _ev("FIT_STARTED")
        est.fit(X_feat[:, None, :], y_tr)
        _ev("FIT_RETURNED")
        _ev("PROBE_CALL_STARTED", "orig")
        pred_orig = np.asarray(est.predict(X_probe[:, None, :]), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "orig")
        pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_orig}).to_csv(attempt_dir / "probe_orig.csv", index=False, float_format="%.17g")
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)
        _ev("ARTIFACT_SAVE_COMPLETED")
        del est
        gc.collect()

        _ev("LOAD_STARTED")
        with artifact_path.open("rb") as f:
            est_rel = pickle.load(f)
        _ev("LOAD_RETURNED")
        _ev("LOADED_STATE_VERIFIED")
        _ev("PROBE_CALL_STARTED", "reload")
        pred_rel = np.asarray(est_rel.predict(X_probe[:, None, :]), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", "reload")
        predict_fn = lambda X_in: np.asarray(est_rel.predict(apply_representation(X_in, rep)[:, None, :]), dtype=np.float64).reshape(-1)
    else:
        raise ValueError(f"Unsupported model_id: {model_id}")

    fit_probe_sec = time.monotonic() - t0
    art_sha = sha256_file(artifact_path)
    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_rel}).to_csv(attempt_dir / "probe_reload.csv", index=False, float_format="%.17g")

    (attempt_dir / "probe_summary.json").write_text(
        json.dumps(
            {
                "run_id": spec["run_id"], "attempt_id": spec["attempt_id"], "slot_id": spec["slot_id"],
                "pipeline_id": spec["pipeline_id"], "model_id": model_id, "fold_id": int(spec["fold_id"]),
                "heldout_series": spec["heldout_series"], "artifact_path": str(artifact_path), "artifact_sha256": art_sha,
                "device": device_used, "actual_epochs": actual_epochs, "optimizer_steps": optimizer_steps,
                "trainable_params": trainable_params, "pooling_buffer_verified": pooling_buffer_verified,
                "standardizer_verified": standardizer_verified, "peak_cuda_alloc_mb": peak_cuda_alloc_mb,
                "peak_cuda_reserved_mb": peak_cuda_reserved_mb, "fit_and_probe_sec": float(fit_probe_sec),
                "reload_max_abs_diff_um": float(np.max(np.abs(pred_orig - pred_rel))),
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    decision = _wait_and_verify_g08_token(attempt_dir / "g08_handshake.json", spec)
    if decision != "PROCEED":
        sys.exit(2)

    t_inf0 = time.monotonic()
    frames: List[pd.DataFrame] = []
    for item in spec["eval_matrices"]:
        cond = item["condition_id"]
        ep = Path(item["new_matrix_path"])
        with np.load(ep) as d:
            for forbidden in ("y", "y_true", "y_val", "target", "label", "width_um", "MANwidth"):
                if forbidden in d.files:
                    raise ValueError(f"Forbidden label key {forbidden} in {ep}")
            X_val = np.ascontiguousarray(d["X_val"], dtype=np.float32)
            row_ids = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
        y_pred = predict_fn(X_val)
        frames.append(
            pd.DataFrame(
                {
                    "run_id": spec["run_id"], "attempt_id": spec["attempt_id"], "protocol_id": "M08B2_LOSO",
                    "model_id": model_id, "pipeline_id": spec["pipeline_id"], "role_id": spec["role_id"],
                    "fold_id": int(spec["fold_id"]), "heldout_series": spec["heldout_series"],
                    "condition_id": cond, "source_row_id": row_ids, "y_pred_raw_um": y_pred,
                }
            )
        )
    out_df = pd.concat(frames, ignore_index=True)
    staged_path = attempt_dir / "staged_predictions.csv.gz"
    out_df.to_csv(staged_path, index=False, compression="gzip", float_format="%.17g")
    inf_sec = time.monotonic() - t_inf0

    (attempt_dir / "inference_summary.json").write_text(
        json.dumps(
            {
                "slot_id": spec["slot_id"], "n_conditions": len(spec["eval_matrices"]), "n_rows": int(len(out_df)),
                "inference_wall_sec": float(inf_sec), "staged_predictions_sha256": sha256_file(staged_path),
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
