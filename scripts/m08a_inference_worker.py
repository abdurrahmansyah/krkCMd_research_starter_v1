"""Isolated M08A reloaded inference worker for all 17 Protocol B conditions."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import pickle
import sys
import time
from typing import Any, Dict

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


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    model_id = spec["model_id"]
    rep = spec["representation"]
    cfg = dict(spec["config"])
    artifact_path = Path(spec["artifact_path"])
    if not artifact_path.is_file():
        raise FileNotFoundError(f"Artifact missing on reload: {artifact_path}")

    actual_art_sha = sha256_file(artifact_path)
    if actual_art_sha != spec["expected_artifact_sha256"]:
        raise ValueError(f"Artifact SHA-256 mismatch on reload: {actual_art_sha} != {spec['expected_artifact_sha256']}")

    # Reload model from persisted artifact
    predict_fn = None
    if model_id in {"RF01", "RF02", "ML01", "ML02", "ML04", "ML05", "ML06", "DL03"}:
        with artifact_path.open("rb") as f:
            est = pickle.load(f)

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            X_feat = apply_representation(X_raw, rep)
            return np.asarray(est.predict(X_feat), dtype=np.float64).reshape(-1)

    elif model_id in {"SG04", "SG06"}:
        with artifact_path.open("rb") as f:
            est = pickle.load(f)

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            X_feat = apply_representation(X_raw, rep)
            return np.asarray(est.predict(X_feat[:, None, :]), dtype=np.float64).reshape(-1)

    elif model_id == "DL04":
        import torch

        tabr_root = REPO_ROOT / "data" / "external" / "tabular-dl-tabr"
        os.environ.setdefault("PROJECT_DIR", str(tabr_root))
        if str(tabr_root) not in sys.path:
            sys.path.insert(0, str(tabr_root))
        from bin.tabr import Model  # type: ignore

        ckpt = torch.load(artifact_path, map_location="cpu", weights_only=False)
        model = Model(
            n_num_features=int(ckpt["xt_n"].shape[1]),
            n_bin_features=0,
            cat_cardinalities=[],
            n_classes=None,
            num_embeddings=None,
            d_main=int(cfg.get("d_main", 64)),
            d_multiplier=float(cfg.get("d_multiplier", 2.0)),
            encoder_n_blocks=int(cfg.get("encoder_n_blocks", 1)),
            predictor_n_blocks=int(cfg.get("predictor_n_blocks", 1)),
            mixer_normalization="auto",
            context_dropout=0.1,
            dropout0=0.1,
            dropout1="dropout0",
            normalization="LayerNorm",
            activation="ReLU",
        ).to("cpu")
        model.load_state_dict(ckpt["state_dict"])
        model.eval()
        xt_n = ckpt["xt_n"]
        yt_n = ckpt["yt_n"]
        x_mean = np.asarray(ckpt["x_mean"], dtype=np.float32)
        x_std = np.asarray(ckpt["x_std"], dtype=np.float32)
        y_mean = float(ckpt["y_mean"])
        y_std = float(ckpt["y_std"])
        bs = int(cfg.get("batch_size", 64))
        ctx = int(cfg.get("context_size", 32))

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            X_feat = apply_representation(X_raw, rep)
            xv_n = torch.from_numpy(((X_feat - x_mean) / x_std).astype(np.float32))
            preds = []
            with torch.no_grad():
                for i in range(0, xv_n.shape[0], bs):
                    p = model(
                        x_={"num": xv_n[i : i + bs]},
                        y=None,
                        candidate_x_={"num": xt_n},
                        candidate_y=yt_n,
                        context_size=min(ctx, xt_n.shape[0]),
                        is_train=False,
                    ).squeeze(-1)
                    preds.append(p.numpy())
            return (np.concatenate(preds, axis=0).astype(np.float64) * y_std) + y_mean

    elif model_id == "DL05":
        import torch
        import tabm

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for DL05 reload")
        device = torch.device("cuda:0")
        ckpt = torch.load(artifact_path, map_location="cpu", weights_only=False)
        model = tabm.TabM.make(
            n_num_features=int(cfg.get("n_num_features", 501)),
            k=int(cfg.get("k_ensemble_size", 8)),
            d_out=int(cfg.get("d_out", 1)),
            n_blocks=2,
            d_block=128,
        )
        model.load_state_dict(ckpt["state_dict"])
        model.to(device)
        model.eval()
        x_mean = np.asarray(ckpt["x_mean"], dtype=np.float32)
        x_std = np.asarray(ckpt["x_std"], dtype=np.float32)
        y_mean = float(ckpt["y_mean"])
        y_std = float(ckpt["y_std"])

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            X_feat = apply_representation(X_raw, rep)
            xv_n = torch.from_numpy(((X_feat - x_mean) / x_std).astype(np.float32)).to(device)
            with torch.no_grad():
                p = model(xv_n, None).mean(dim=1).squeeze(-1)
            return (p.cpu().numpy().astype(np.float64) * y_std) + y_mean

    elif model_id in {"HY03_SINGLE_RAW", "HY03_DUAL_CONCAT"}:
        import torch
        from src.evaluation.m07c_hy03_persistence import predict_profiles_um
        from src.evaluation.m07c_hy03_persistence_v1_1 import load_hy03_v11_artifact

        variant_id = str(cfg["variant"])
        device = torch.device("cuda:0")
        model, std, _meta = load_hy03_v11_artifact(artifact_path, variant_id, device)

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            y_p, _ = predict_profiles_um(model, X_raw, variant_id, std, device=device)
            return y_p

    elif model_id == "FM03":
        import torch
        from tabicl import TabICLRegressor

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for FM03 reload")
        ctx_data = np.load(artifact_path)
        X_ctx = np.ascontiguousarray(ctx_data["X_tr_full"], dtype=np.float32)
        y_ctx = np.ascontiguousarray(ctx_data["y_tr_full"], dtype=np.float64)
        est = TabICLRegressor(**cfg)
        est.fit(X_ctx, y_ctx)
        torch.cuda.synchronize()

        def predict_fn(X_raw: np.ndarray) -> np.ndarray:
            y_p = np.asarray(est.predict(X_raw), dtype=np.float64).reshape(-1)
            torch.cuda.synchronize()
            return y_p

    else:
        raise ValueError(f"Unsupported model_id for inference worker: {model_id}")

    # Reload parity probe (64 rows of CLEAN)
    probe_npz = np.load(spec["probe_npz_path"])
    X_probe_raw = np.ascontiguousarray(probe_npz["X_val"][:64], dtype=np.float32)
    y_probe_reload = predict_fn(X_probe_raw)
    y_probe_train = np.asarray(spec["y_probe_train"], dtype=np.float64)
    abs_diff = np.abs(y_probe_reload - y_probe_train)
    reload_max_diff = float(abs_diff.max())

    probe_csv = Path(spec["reload_probe_csv"])
    probe_csv.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({
        "row_idx": np.arange(len(y_probe_train)),
        "y_probe_train": y_probe_train,
        "y_probe_reload": y_probe_reload,
        "abs_diff": abs_diff,
    }).to_csv(probe_csv, index=False)

    # Evaluate all 17 conditions
    t0 = time.perf_counter()
    eval_hashes = {}
    eval_dtypes = {}
    pred_frames = []

    for item in spec["eval_matrices"]:
        cid = item["condition_id"]
        npz = np.load(item["npz_path"])
        X_val = npz["X_val"]
        y_val = np.ascontiguousarray(npz["y_val"], dtype=np.float64)
        ids = np.ascontiguousarray(npz["source_row_id"], dtype=np.int64)

        x_sha = array_sha256(X_val)
        y_sha = array_sha256(y_val)
        id_sha = array_sha256(ids)
        if x_sha != item["array_sha256"]:
            raise ValueError(f"Eval matrix X hash mismatch for {cid}: {x_sha} != {item['array_sha256']}")
        if y_sha != item["y_val_sha256"]:
            raise ValueError(f"Eval matrix y hash mismatch for {cid}: {y_sha} != {item['y_val_sha256']}")
        if id_sha != item["source_row_id_sha256"]:
            raise ValueError(f"Eval matrix ids hash mismatch for {cid}: {id_sha} != {item['source_row_id_sha256']}")

        eval_hashes[cid] = x_sha
        eval_dtypes[cid] = str(X_val.dtype)

        y_raw = np.asarray(predict_fn(X_val), dtype=np.float64).reshape(-1)
        y_nn = np.maximum(0.0, y_raw)
        pred_frames.append(
            pd.DataFrame({
                "pipeline_id": spec["pipeline_id"],
                "fold": int(spec["fold_id"]),
                "condition_id": cid,
                "source_row_id": ids,
                "y_true": y_val,
                "y_pred_raw": y_raw,
                "y_pred_nonneg": y_nn,
                "units": "um",
            })
        )

    predict_sec = time.perf_counter() - t0
    pred_df = pd.concat(pred_frames, ignore_index=True)
    pred_path = Path(spec["staged_predictions_parquet"])
    pred_path.parent.mkdir(parents=True, exist_ok=True)
    pred_df.to_csv(pred_path, index=False, compression="gzip", float_format="%.17g")

    atomic_write_json(
        Path(spec["inf_worker_json"]),
        {
            "status": "COMPLETE",
            "pipeline_id": spec["pipeline_id"],
            "fold_id": spec["fold_id"],
            "artifact_sha256": actual_art_sha,
            "reload_artifact_hash_match": True,
            "inference_used_reloaded_artifact": True,
            "reload_max_diff_um": reload_max_diff,
            "eval_matrix_hashes": eval_hashes,
            "eval_matrix_dtypes": eval_dtypes,
            "n_prediction_rows": int(len(pred_df)),
            "predict_sec": float(predict_sec),
        },
    )


if __name__ == "__main__":
    main()
