"""
src/evaluation/m05c_final_refit_worker.py

Post-freeze final refit on Protocol A train (12,216) and single post-HPO validation
on Protocol A validation (3,060). Strictly excludes historical test (3,822).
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
from typing import Any, Dict

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from evaluation.m05_inner_cv_worker import _run_pytorch_d011c  # noqa: E402


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--config-id", required=True)
    parser.add_argument("--freeze-json", required=True)
    parser.add_argument("--config-json", required=True)
    parser.add_argument("--train-npz", required=True)
    parser.add_argument("--train-meta", required=True)
    parser.add_argument("--val-npz", required=True)
    parser.add_argument("--val-meta", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--artifact-dir", required=True)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    # Enforce immutable freeze gate before touching validation data
    freeze_path = Path(args.freeze_json)
    if not freeze_path.exists():
        raise PermissionError("Configuration freeze record missing; post-HPO validation blocked.")

    cfg_path = Path(args.config_json)
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg_hash = _sha256_file(cfg_path)

    tr_npz = np.load(args.train_npz)
    va_npz = np.load(args.val_npz)
    X_tr = tr_npz["X"].astype(np.float32)
    y_tr = tr_npz["y"].astype(np.float64)
    X_val = va_npz["X"].astype(np.float32)
    y_val = va_npz["y"].astype(np.float64)
    tr_meta = pd.read_csv(args.train_meta)
    va_meta = pd.read_csv(args.val_meta)
    assert X_tr.shape == (12216, 501) and X_val.shape == (3060, 501)

    # Deterministic 80/20 image-group early-stopping split inside 12,216 train rows for D-011C
    igs = sorted(tr_meta["image_group"].unique())
    rng = np.random.default_rng(args.seed)
    perm = rng.permutation(len(igs))
    n_es = max(1, int(round(len(igs) * 0.20)))
    es_igs = set(np.array(igs)[perm[:n_es]].tolist())
    opt_mask = (~tr_meta["image_group"].isin(es_igs)).to_numpy()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    art_dir = Path(args.artifact_dir)
    art_dir.mkdir(parents=True, exist_ok=True)

    mid = args.model_id
    t0 = time.perf_counter()
    epoch_sec, refit_sec, pred_sec = 0.0, 0.0, 0.0
    best_epoch, param_count = None, None
    device = "cpu"
    pa, pr = None, None
    proc_id = "FULL_TRAIN_REFIT"

    if mid in {"RF01", "RF02", "ML01", "ML02"}:
        from sklearn.dummy import DummyRegressor
        from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
        from sklearn.linear_model import LinearRegression
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        if mid == "RF01":
            est = DummyRegressor(**cfg)
        elif mid == "RF02":
            est = make_pipeline(StandardScaler(), LinearRegression(**cfg))
        elif mid == "ML01":
            est = ExtraTreesRegressor(**cfg)
        else:
            est = RandomForestRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        refit_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp_raw = est.predict(X_val).astype(np.float64)
        pred_sec = time.perf_counter() - t2
        art_path = art_dir / f"{mid}_m05c_final.pkl"
        with art_path.open("wb") as f:
            pickle.dump(est, f)

    elif mid in {"ML04", "ML05", "ML06"}:
        if mid == "ML04":
            import xgboost as xgb
            est = xgb.XGBRegressor(**cfg)
        elif mid == "ML05":
            import lightgbm as lgb
            est = lgb.LGBMRegressor(**cfg)
        else:
            from catboost import CatBoostRegressor
            est = CatBoostRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        refit_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp_raw = est.predict(X_val).astype(np.float64)
        pred_sec = time.perf_counter() - t2
        art_path = art_dir / f"{mid}_m05c_final.pkl"
        with art_path.open("wb") as f:
            pickle.dump(est, f)

    elif mid == "DL02":
        from rtdl_revisiting_models import FTTransformer
        def build_ftt():
            return FTTransformer(
                n_cont_features=501, cat_cardinalities=[], d_out=1,
                n_blocks=int(cfg.get("n_blocks", 3)), d_block=int(cfg.get("d_block", 64)),
                attention_n_heads=int(cfg.get("attention_n_heads", 4)),
                ffn_d_hidden_multiplier=float(cfg.get("ffn_d_hidden_multiplier", 1.333)),
                attention_dropout=float(cfg.get("attention_dropout", 0.1)),
                ffn_dropout=float(cfg.get("ffn_dropout", 0.1)),
                residual_dropout=float(cfg.get("residual_dropout", 0.0)),
            )
        r = _run_pytorch_d011c(
            build_ftt, X_tr, y_tr, opt_mask, X_val,
            is_3d=False, zero_center_only=False, pi2mi_scale=None,
            optimizer_name="AdamW", lr=float(cfg.get("lr", 5e-4)), momentum=0.0,
            weight_decay=float(cfg.get("weight_decay", 1e-5)),
            batch_size=int(cfg.get("batch_size", 64)), max_epochs=int(cfg.get("max_epochs", 80)),
            patience=int(cfg.get("early_stopping_patience", 12)), seed=args.seed,
            forward_fn=lambda m, xb: m(xb, None).squeeze(-1),
        )
        yp_raw, epoch_sec, refit_sec, pred_sec = r["y_pred_raw"], r["epoch_select_sec"], r["train_or_refit_sec"], r["predict_sec"]
        best_epoch, param_count, device, pa, pr = r["best_epoch"], r["param_count"], r["device"], r["peak_cuda_alloc_mb"], r["peak_cuda_res_mb"]
        proc_id = r["procedure_id"]
        art_path = art_dir / f"{mid}_m05c_final_meta.json"
        _atomic_write_json(art_path, {"model_id": mid, "best_epoch": best_epoch, "config": cfg, "param_count": param_count})

    elif mid == "RF05":
        import torch.nn as nn
        def build_dlm():
            return nn.Sequential(
                nn.Conv1d(1, 64, kernel_size=4, stride=1, padding="same"), nn.BatchNorm1d(64), nn.ReLU(),
                nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
                nn.Conv1d(64, 32, kernel_size=16, stride=1, padding="same"), nn.BatchNorm1d(32), nn.ReLU(),
                nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
                nn.Conv1d(32, 32, kernel_size=32, stride=1, padding="same"), nn.BatchNorm1d(32), nn.ReLU(),
                nn.Dropout(p=0.2), nn.Flatten(), nn.LazyLinear(1),
            )
        r = _run_pytorch_d011c(
            build_dlm, X_tr, y_tr, opt_mask, X_val,
            is_3d=True, zero_center_only=True, pi2mi_scale=float(cfg.get("target_scale_pi2mi", 3.96875)),
            optimizer_name="SGD", lr=float(cfg.get("lr", 1e-3)), momentum=float(cfg.get("momentum", 0.9)),
            weight_decay=0.0, batch_size=int(cfg.get("batch_size", 128)), max_epochs=int(cfg.get("max_epochs", 50)),
            patience=int(cfg.get("early_stopping_patience", 15)), seed=args.seed,
            forward_fn=lambda m, xb: m(xb).squeeze(-1),
        )
        yp_raw, epoch_sec, refit_sec, pred_sec = r["y_pred_raw"], r["epoch_select_sec"], r["train_or_refit_sec"], r["predict_sec"]
        best_epoch, param_count, device, pa, pr = r["best_epoch"], r["param_count"], r["device"], r["peak_cuda_alloc_mb"], r["peak_cuda_res_mb"]
        proc_id = r["procedure_id"]
        art_path = art_dir / f"{mid}_m05c_final_meta.json"
        _atomic_write_json(art_path, {"model_id": mid, "best_epoch": best_epoch, "config": cfg, "param_count": param_count})

    elif mid == "DL03":
        import torch
        from pytabkit import RealMLP_TD_Regressor
        if torch.cuda.is_available():
            torch.cuda.init()
            torch.cuda.reset_peak_memory_stats(0)
        est = RealMLP_TD_Regressor(
            n_epochs=int(cfg.get("n_epochs", 100)),
            batch_size=int(cfg.get("batch_size", 128)),
            lr=float(cfg.get("lr", 0.04)),
            hidden_sizes=cfg.get("hidden_sizes", [256, 256, 256]),
            device="cuda:0",
            random_state=args.seed,
            use_early_stopping=False,
            val_fraction=0.0,
        )
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        refit_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp_raw = np.asarray(est.predict(X_val), dtype=np.float64).reshape(-1)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        pred_sec = time.perf_counter() - t2
        device = "cuda:0"
        proc_id = "REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS"
        best_epoch = int(cfg.get("n_epochs", 100))
        if torch.cuda.is_available():
            pa = round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3)
            pr = round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3)
        art_path = art_dir / f"{mid}_m05c_final.pkl"
        with art_path.open("wb") as f:
            pickle.dump(est, f)

    elif mid == "SG06":
        from aeon.regression.convolution_based import MultiRocketHydraRegressor
        est = MultiRocketHydraRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr[:, None, :], y_tr)
        refit_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp_raw = np.asarray(est.predict(X_val[:, None, :]), dtype=np.float64).reshape(-1)
        pred_sec = time.perf_counter() - t2
        art_path = art_dir / f"{mid}_m05c_final.pkl"
        with art_path.open("wb") as f:
            pickle.dump(est, f)

    elif mid == "FM03":
        import torch
        from tabicl import TabICLRegressor
        if torch.cuda.is_available():
            torch.cuda.init()
            torch.cuda.reset_peak_memory_stats(0)
        est = TabICLRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        refit_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp_raw = np.asarray(est.predict(X_val), dtype=np.float64).reshape(-1)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        pred_sec = time.perf_counter() - t2
        device = "cuda:0"
        proc_id = "PRETRAINED_IN_CONTEXT_FOLD_DB"
        if torch.cuda.is_available():
            pa = round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3)
            pr = round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3)
        art_path = art_dir / f"{mid}_m05c_context_meta.json"
        _atomic_write_json(art_path, {"model_id": mid, "config": cfg, "context_rows": 12216})

    else:
        raise ValueError(f"Unsupported final refit model_id: {mid}")

    total_sec = time.perf_counter() - t0
    if yp_raw.shape != (3060,) or not np.isfinite(yp_raw).all():
        raise ValueError(f"Invalid post-HPO validation predictions for {mid}")

    yp_clip = np.maximum(0.0, yp_raw)
    pred_df = va_meta.copy()
    pred_df.insert(0, "seed", args.seed)
    pred_df.insert(0, "procedure_id", proc_id)
    pred_df.insert(0, "config_sha256", cfg_hash)
    pred_df.insert(0, "config_id", args.config_id)
    pred_df.insert(0, "model_id", mid)
    pred_df.insert(0, "run_id", args.run_id)
    pred_df["y_true_um"] = y_val
    pred_df["y_pred_raw_um"] = yp_raw
    pred_df["y_pred_nonnegative_um"] = yp_clip
    pred_df["raw_signed_error_um"] = yp_raw - y_val
    pred_df["raw_absolute_error_um"] = np.abs(yp_raw - y_val)
    pred_df.to_csv(out_dir / "post_hpo_predictions.csv", index=False)

    res = {
        "status": "PASS",
        "model_id": mid,
        "config_id": args.config_id,
        "config_sha256": cfg_hash,
        "procedure_id": proc_id,
        "train_rows": 12216,
        "opt_rows": int(opt_mask.sum()) if proc_id == "D011C_REINIT_FULL_INNER_REFIT" else 12216,
        "es_rows": int((~opt_mask).sum()) if proc_id == "D011C_REINIT_FULL_INNER_REFIT" else 0,
        "val_rows": 3060,
        "val_raw_mae_um": float(np.mean(np.abs(yp_raw - y_val))),
        "val_raw_rmse_um": float(np.sqrt(np.mean((yp_raw - y_val) ** 2))),
        "epoch_select_sec": round(epoch_sec, 4),
        "refit_sec": round(refit_sec, 4),
        "predict_sec": round(pred_sec, 4),
        "total_elapsed_sec": round(total_sec, 4),
        "best_epoch": best_epoch,
        "param_count": param_count,
        "device": device,
        "peak_cuda_alloc_mb": pa,
        "peak_cuda_res_mb": pr,
        "artifact_path": str(art_path),
        "artifact_size_bytes": int(art_path.stat().st_size),
        "artifact_sha256": _sha256_file(art_path),
    }
    _atomic_write_json(out_dir / "refit_worker_result.json", res)
    print(f"POST_HPO_PASS {mid} val_mae={res['val_raw_mae_um']:.4f} wall={total_sec:.2f}s")


if __name__ == "__main__":
    main()
