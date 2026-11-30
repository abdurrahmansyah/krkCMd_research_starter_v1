"""
src/evaluation/m05_inner_cv_worker.py

Isolated 3-fold inner-CV worker for M05 (Scope A: Protocol A train rows ONLY).
Implements D-011C (group-aware epoch selection + full-inner-train refit) for PyTorch models.
Never accesses historical validation (3,060) or historical test (3,822).
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import pickle
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
FEATURE_COLS = [f"x{i}" for i in range(1, 502)]
TARGET_COL = "MANwidth"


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


def _gpu_sync_and_stats() -> Tuple[Optional[float], Optional[float]]:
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


def load_inner_fold_arrays(
    inner_cv_manifest: Path,
    es_manifest: Path,
    fold_id: int,
    train_npz: Optional[Path] = None,
    train_meta_csv: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    Load strictly Protocol A train rows (12,216) mapped to inner_fold.
    When train_npz/train_meta_csv are provided (M05C Scope A isolation), the worker
    never opens data/raw/krkCMd_table.csv.
    """
    man = pd.read_csv(inner_cv_manifest)
    if len(man) != 12216 or not (man["historical_split"] == "train").all():
        raise ValueError("Inner CV manifest must contain exactly 12,216 historical train rows.")

    es_df = pd.read_csv(es_manifest)
    if train_npz is not None and train_meta_csv is not None:
        npz = np.load(train_npz)
        row_ids = npz["source_row_id"].astype(np.int64)
        X_all = npz["X"].astype(np.float32)
        y_all = npz["y"].astype(np.float64)
        if len(row_ids) != 12216 or X_all.shape != (12216, 501):
            raise ValueError(f"Isolated train_npz shape mismatch: {X_all.shape}")
        id_to_idx = {int(rid): i for i, rid in enumerate(row_ids)}
        train_sub = man.copy()
        idx_arr = np.array([id_to_idx[int(r)] for r in train_sub["source_row_id"]], dtype=np.int64)
        eval_mask = (train_sub["inner_fold"] == fold_id).to_numpy()
        eval_df = train_sub.loc[eval_mask].reset_index(drop=True)
        tr_df = train_sub.loc[~eval_mask].reset_index(drop=True)
        eval_pos = idx_arr[eval_mask]
        tr_pos = idx_arr[~eval_mask]
        tr_df = tr_df.merge(es_df[["source_row_id", "es_role"]], on="source_row_id", how="inner")
        opt_mask = (tr_df["es_role"] == "opt_train").to_numpy()
        return {
            "X_tr_full": X_all[tr_pos],
            "y_tr_full": y_all[tr_pos],
            "opt_mask": opt_mask,
            "X_eval": X_all[eval_pos],
            "y_eval": y_all[eval_pos],
            "eval_meta": eval_df[
                ["source_row_id", "Series", "Image", "Gridline", "Stage", "group_id", "image_group", "historical_split"]
            ].copy(),
            "audit": {
                "fold_id": fold_id,
                "train_full_rows": int(len(tr_df)),
                "opt_train_rows": int(opt_mask.sum()),
                "early_stop_rows": int((~opt_mask).sum()),
                "eval_rows": int(len(eval_df)),
                "val_rows_exposed": 0,
                "test_rows_exposed": 0,
                "isolated_train_npz": True,
            },
        }

    raw = pd.read_csv(ROOT / "data" / "raw" / "krkCMd_table.csv")
    raw["source_row_id"] = np.arange(len(raw), dtype=np.int64)
    train_sub = raw[["source_row_id"] + FEATURE_COLS + [TARGET_COL]].merge(man, on="source_row_id", how="inner")
    if len(train_sub) != 12216:
        raise ValueError(f"Expected 12,216 inner CV rows, got {len(train_sub)}.")

    eval_df = train_sub.loc[train_sub["inner_fold"] == fold_id].sort_values("source_row_id").reset_index(drop=True)
    tr_df = train_sub.loc[train_sub["inner_fold"] != fold_id].sort_values("source_row_id").reset_index(drop=True)
    tr_df = tr_df.merge(es_df[["source_row_id", "es_role"]], on="source_row_id", how="inner")

    if len(tr_df) + len(eval_df) != 12216:
        raise ValueError("Inner fold split does not partition 12,216 rows.")

    opt_mask = (tr_df["es_role"] == "opt_train").to_numpy()
    return {
        "X_tr_full": tr_df[FEATURE_COLS].to_numpy(dtype=np.float32),
        "y_tr_full": tr_df[TARGET_COL].to_numpy(dtype=np.float64),
        "opt_mask": opt_mask,
        "X_eval": eval_df[FEATURE_COLS].to_numpy(dtype=np.float32),
        "y_eval": eval_df[TARGET_COL].to_numpy(dtype=np.float64),
        "eval_meta": eval_df[
            ["source_row_id", "Series", "Image", "Gridline", "Stage", "group_id", "image_group", "historical_split"]
        ].copy(),
        "audit": {
            "fold_id": fold_id,
            "train_full_rows": int(len(tr_df)),
            "opt_train_rows": int(opt_mask.sum()),
            "early_stop_rows": int((~opt_mask).sum()),
            "eval_rows": int(len(eval_df)),
            "val_rows_exposed": 0,
            "test_rows_exposed": 0,
        },
    }


def _run_pytorch_d011c(
    model_builder,
    X_tr_full: np.ndarray,
    y_tr_full: np.ndarray,
    opt_mask: np.ndarray,
    X_eval: np.ndarray,
    *,
    is_3d: bool,
    zero_center_only: bool,
    pi2mi_scale: Optional[float],
    optimizer_name: str,
    lr: float,
    momentum: float,
    weight_decay: float,
    batch_size: int,
    max_epochs: int,
    patience: int,
    seed: int,
    forward_fn,
) -> Dict[str, Any]:
    """D-011C: group-aware epoch selection -> reinit -> refit on complete inner train fold."""
    import torch
    from torch.utils.data import DataLoader, TensorDataset

    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    if device == "cuda:0":
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)

    def _prep(X_a, y_a, X_b=None, y_b=None):
        if zero_center_only:
            xm = float(X_a.mean())
            xs = 1.0
            Xa_n = (X_a - xm).astype(np.float32)
            Xb_n = (X_b - xm).astype(np.float32) if X_b is not None else None
        else:
            xm = X_a.mean(axis=0, keepdims=True)
            xs = X_a.std(axis=0, keepdims=True) + 1e-6
            Xa_n = ((X_a - xm) / xs).astype(np.float32)
            Xb_n = ((X_b - xm) / xs).astype(np.float32) if X_b is not None else None
        if is_3d:
            Xa_n = Xa_n[:, None, :]
            if Xb_n is not None:
                Xb_n = Xb_n[:, None, :]
        if pi2mi_scale is not None:
            ym, ys = 0.0, float(pi2mi_scale)
        else:
            ym, ys = float(y_a.mean()), float(y_a.std()) + 1e-6
        ya_n = ((y_a - ym) / ys).astype(np.float32)
        yb_n = ((y_b - ym) / ys).astype(np.float32) if y_b is not None else None
        return Xa_n, ya_n, Xb_n, yb_n, ym, ys

    # Phase 1: Epoch selection on opt_train / early_stop
    X_opt, y_opt = X_tr_full[opt_mask], y_tr_full[opt_mask]
    X_es, y_es = X_tr_full[~opt_mask], y_tr_full[~opt_mask]
    X_opt_n, y_opt_n, X_es_n, y_es_n, _, _ = _prep(X_opt, y_opt, X_es, y_es)

    torch.manual_seed(seed)
    if device == "cuda:0":
        torch.cuda.manual_seed_all(seed)
    m_es = model_builder().to(device)
    with torch.no_grad():
        _ = forward_fn(m_es, torch.from_numpy(X_opt_n[:2]).to(device))
    param_count = int(sum(p.numel() for p in m_es.parameters()))
    opt = torch.optim.SGD(m_es.parameters(), lr=lr, momentum=momentum) if optimizer_name == "SGD" else torch.optim.AdamW(m_es.parameters(), lr=lr, weight_decay=weight_decay)
    loss_fn = torch.nn.MSELoss()
    dl_opt = DataLoader(TensorDataset(torch.from_numpy(X_opt_n), torch.from_numpy(y_opt_n)), batch_size=batch_size, shuffle=True, generator=torch.Generator().manual_seed(seed))
    dl_es = DataLoader(TensorDataset(torch.from_numpy(X_es_n), torch.from_numpy(y_es_n)), batch_size=max(128, batch_size), shuffle=False)

    t_es0 = time.perf_counter()
    best_loss = float("inf")
    best_epoch = 1
    no_imp = 0
    for ep in range(1, max_epochs + 1):
        m_es.train()
        for xb, yb in dl_opt:
            xb, yb = xb.to(device), yb.to(device)
            opt.zero_grad(set_to_none=True)
            loss = loss_fn(forward_fn(m_es, xb), yb)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite loss at epoch {ep}")
            loss.backward()
            opt.step()
        m_es.eval()
        es_sum, es_n = 0.0, 0
        with torch.no_grad():
            for xb, yb in dl_es:
                xb, yb = xb.to(device), yb.to(device)
                es_sum += float(loss_fn(forward_fn(m_es, xb), yb).item()) * xb.shape[0]
                es_n += xb.shape[0]
        es_mse = es_sum / max(1, es_n)
        if es_mse < best_loss - 1e-6:
            best_loss = es_mse
            best_epoch = ep
            no_imp = 0
        else:
            no_imp += 1
            if no_imp >= patience:
                break
    if device == "cuda:0":
        torch.cuda.synchronize()
    es_sec = time.perf_counter() - t_es0
    del m_es

    # Phase 2: Reinitialize and refit on COMPLETE inner train fold for best_epoch
    X_full_n, y_full_n, X_eval_n, _, ym_full, ys_full = _prep(X_tr_full, y_tr_full, X_eval, None)
    torch.manual_seed(seed)
    if device == "cuda:0":
        torch.cuda.manual_seed_all(seed)
    m_refit = model_builder().to(device)
    opt_r = torch.optim.SGD(m_refit.parameters(), lr=lr, momentum=momentum) if optimizer_name == "SGD" else torch.optim.AdamW(m_refit.parameters(), lr=lr, weight_decay=weight_decay)
    dl_full = DataLoader(TensorDataset(torch.from_numpy(X_full_n), torch.from_numpy(y_full_n)), batch_size=batch_size, shuffle=True, generator=torch.Generator().manual_seed(seed))

    t_ref0 = time.perf_counter()
    m_refit.train()
    for ep in range(1, best_epoch + 1):
        for xb, yb in dl_full:
            xb, yb = xb.to(device), yb.to(device)
            opt_r.zero_grad(set_to_none=True)
            loss = loss_fn(forward_fn(m_refit, xb), yb)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite refit loss at epoch {ep}")
            loss.backward()
            opt_r.step()
    if device == "cuda:0":
        torch.cuda.synchronize()
    refit_sec = time.perf_counter() - t_ref0

    t_pred0 = time.perf_counter()
    m_refit.eval()
    preds = []
    with torch.no_grad():
        for i in range(0, X_eval_n.shape[0], 256):
            xb = torch.from_numpy(X_eval_n[i : i + 256]).to(device)
            preds.append(forward_fn(m_refit, xb).detach().cpu().numpy())
    if device == "cuda:0":
        torch.cuda.synchronize()
    pred_sec = time.perf_counter() - t_pred0

    y_pred_raw = np.concatenate(preds, axis=0).astype(np.float64) * ys_full + ym_full
    pa, pr = _gpu_sync_and_stats()
    return {
        "y_pred_raw": y_pred_raw,
        "epoch_select_sec": es_sec,
        "train_or_refit_sec": refit_sec,
        "predict_sec": pred_sec,
        "best_epoch": best_epoch,
        "param_count": param_count,
        "device": device,
        "peak_cuda_alloc_mb": pa,
        "peak_cuda_res_mb": pr,
        "procedure_id": "D011C_REINIT_FULL_INNER_REFIT",
    }


def run_fold(model_id: str, cfg: Dict[str, Any], fdata: Dict[str, Any], seed: int) -> Dict[str, Any]:
    X_tr = fdata["X_tr_full"]
    y_tr = fdata["y_tr_full"]
    X_ev = fdata["X_eval"]

    if model_id in {"RF01", "RF02", "ML01", "ML02"}:
        from sklearn.dummy import DummyRegressor
        from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
        from sklearn.linear_model import LinearRegression
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        if model_id == "RF01":
            est = DummyRegressor(**cfg)
        elif model_id == "RF02":
            est = make_pipeline(StandardScaler(), LinearRegression(**cfg))
        elif model_id == "ML01":
            est = ExtraTreesRegressor(**cfg)
        else:
            est = RandomForestRegressor(**cfg)

        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        tr_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp = est.predict(X_ev).astype(np.float64)
        pr_sec = time.perf_counter() - t2
        return {
            "y_pred_raw": yp, "epoch_select_sec": 0.0, "train_or_refit_sec": tr_sec, "predict_sec": pr_sec,
            "best_epoch": None, "param_count": None, "device": "cpu", "peak_cuda_alloc_mb": None, "peak_cuda_res_mb": None,
            "procedure_id": "FULL_INNER_TRAIN_FIT",
        }

    if model_id in {"ML04", "ML05", "ML06"}:
        if model_id == "ML04":
            import xgboost as xgb
            est = xgb.XGBRegressor(**cfg)
        elif model_id == "ML05":
            import lightgbm as lgb
            est = lgb.LGBMRegressor(**cfg)
        else:
            from catboost import CatBoostRegressor
            est = CatBoostRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        tr_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp = est.predict(X_ev).astype(np.float64)
        pr_sec = time.perf_counter() - t2
        return {
            "y_pred_raw": yp, "epoch_select_sec": 0.0, "train_or_refit_sec": tr_sec, "predict_sec": pr_sec,
            "best_epoch": None, "param_count": None, "device": "cpu", "peak_cuda_alloc_mb": None, "peak_cuda_res_mb": None,
            "procedure_id": "FULL_INNER_TRAIN_FIT",
        }

    if model_id == "DL02":
        from rtdl_revisiting_models import FTTransformer
        def build_ftt():
            return FTTransformer(
                n_cont_features=501, cat_cardinalities=[], d_out=1,
                n_blocks=int(cfg.get("n_blocks", 3)), d_block=int(cfg.get("d_block", 64)),
                attention_n_heads=int(cfg.get("attention_n_heads", 4)),
                ffn_d_hidden_multiplier=float(cfg.get("ffn_d_hidden_multiplier", 4 / 3)),
                attention_dropout=float(cfg.get("attention_dropout", 0.1)),
                ffn_dropout=float(cfg.get("ffn_dropout", 0.1)),
                residual_dropout=float(cfg.get("residual_dropout", 0.0)),
            )
        return _run_pytorch_d011c(
            build_ftt, X_tr, y_tr, fdata["opt_mask"], X_ev,
            is_3d=False, zero_center_only=False, pi2mi_scale=None,
            optimizer_name="AdamW", lr=float(cfg.get("lr", 5e-4)), momentum=0.0,
            weight_decay=float(cfg.get("weight_decay", 1e-5)),
            batch_size=int(cfg.get("batch_size", 64)), max_epochs=int(cfg.get("max_epochs", 80)),
            patience=int(cfg.get("early_stopping_patience", 12)), seed=seed,
            forward_fn=lambda m, xb: m(xb, None).squeeze(-1),
        )

    if model_id == "RF05":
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
        return _run_pytorch_d011c(
            build_dlm, X_tr, y_tr, fdata["opt_mask"], X_ev,
            is_3d=True, zero_center_only=True, pi2mi_scale=float(cfg.get("target_scale_pi2mi", 3.96875)),
            optimizer_name="SGD", lr=float(cfg.get("lr", 1e-3)), momentum=float(cfg.get("momentum", 0.9)),
            weight_decay=0.0, batch_size=int(cfg.get("batch_size", 128)), max_epochs=int(cfg.get("max_epochs", 50)),
            patience=int(cfg.get("early_stopping_patience", 15)), seed=seed,
            forward_fn=lambda m, xb: m(xb).squeeze(-1),
        )

    if model_id == "DL03":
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
            random_state=seed,
            use_early_stopping=False,
            val_fraction=0.0,
        )
        t1 = time.perf_counter()
        est.fit(X_tr, y_tr)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        tr_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp = np.asarray(est.predict(X_ev), dtype=np.float64).reshape(-1)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        pr_sec = time.perf_counter() - t2
        pa, pr = _gpu_sync_and_stats()
        return {
            "y_pred_raw": yp, "epoch_select_sec": 0.0, "train_or_refit_sec": tr_sec, "predict_sec": pr_sec,
            "best_epoch": int(cfg.get("n_epochs", 100)), "param_count": None, "device": "cuda:0",
            "peak_cuda_alloc_mb": pa, "peak_cuda_res_mb": pr,
            "procedure_id": "REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS",
        }

    if model_id == "SG06":
        from aeon.regression.convolution_based import MultiRocketHydraRegressor
        est = MultiRocketHydraRegressor(**cfg)
        t1 = time.perf_counter()
        est.fit(X_tr[:, None, :], y_tr)
        tr_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp = np.asarray(est.predict(X_ev[:, None, :]), dtype=np.float64).reshape(-1)
        pr_sec = time.perf_counter() - t2
        return {
            "y_pred_raw": yp, "epoch_select_sec": 0.0, "train_or_refit_sec": tr_sec, "predict_sec": pr_sec,
            "best_epoch": None, "param_count": None, "device": "cpu", "peak_cuda_alloc_mb": None, "peak_cuda_res_mb": None,
            "procedure_id": "FULL_INNER_TRAIN_FIT",
        }

    if model_id == "FM03":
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
        tr_sec = time.perf_counter() - t1
        t2 = time.perf_counter()
        yp = np.asarray(est.predict(X_ev), dtype=np.float64).reshape(-1)
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        pr_sec = time.perf_counter() - t2
        pa, pr = _gpu_sync_and_stats()
        return {
            "y_pred_raw": yp, "epoch_select_sec": 0.0, "train_or_refit_sec": tr_sec, "predict_sec": pr_sec,
            "best_epoch": None, "param_count": None, "device": "cuda:0", "peak_cuda_alloc_mb": pa, "peak_cuda_res_mb": pr,
            "procedure_id": "PRETRAINED_IN_CONTEXT_FOLD_DB",
        }

    raise ValueError(f"Unsupported M05 model_id: {model_id}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--study-id", required=True)
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--trial-id", required=True)
    parser.add_argument("--fold-id", type=int, required=True)
    parser.add_argument("--attempt-id", required=True)
    parser.add_argument("--config-id", required=True)
    parser.add_argument("--inner-cv-manifest", required=True)
    parser.add_argument("--es-manifest", required=True)
    parser.add_argument("--config-json", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train-npz", default=None)
    parser.add_argument("--train-meta", default=None)
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg_path = Path(args.config_json)
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg_hash = _sha256_file(cfg_path)

    fdata = load_inner_fold_arrays(
        Path(args.inner_cv_manifest),
        Path(args.es_manifest),
        args.fold_id,
        train_npz=Path(args.train_npz) if args.train_npz else None,
        train_meta_csv=Path(args.train_meta) if args.train_meta else None,
    )
    t0 = time.perf_counter()
    res = run_fold(args.model_id, cfg, fdata, args.seed)
    total_sec = time.perf_counter() - t0

    yp_raw = np.asarray(res["y_pred_raw"], dtype=np.float64)
    if yp_raw.shape != (len(fdata["y_eval"]),) or not np.isfinite(yp_raw).all():
        raise ValueError("Invalid or non-finite inner-fold predictions.")

    yp_clip = np.maximum(0.0, yp_raw)
    signed_err = yp_raw - fdata["y_eval"]
    abs_err = np.abs(signed_err)

    pred_df = fdata["eval_meta"].copy()
    pred_df.insert(0, "seed", args.seed)
    pred_df.insert(0, "procedure_id", res["procedure_id"])
    pred_df.insert(0, "config_sha256", cfg_hash)
    pred_df.insert(0, "config_id", args.config_id)
    pred_df.insert(0, "attempt_id", args.attempt_id)
    pred_df.insert(0, "fold_id", args.fold_id)
    pred_df.insert(0, "trial_id", args.trial_id)
    pred_df.insert(0, "model_id", args.model_id)
    pred_df.insert(0, "study_id", args.study_id)
    pred_df.insert(0, "run_id", args.run_id)
    pred_df["y_true_um"] = fdata["y_eval"]
    pred_df["y_pred_raw_um"] = yp_raw
    pred_df["y_pred_nonnegative_um"] = yp_clip
    pred_df["raw_signed_error_um"] = signed_err
    pred_df["raw_absolute_error_um"] = abs_err
    pred_df.to_csv(out_dir / "fold_predictions.csv", index=False)

    worker_res = {
        "status": "PASS",
        "model_id": args.model_id,
        "trial_id": args.trial_id,
        "fold_id": args.fold_id,
        "attempt_id": args.attempt_id,
        "config_id": args.config_id,
        "config_sha256": cfg_hash,
        "procedure_id": res["procedure_id"],
        "n_eval": int(len(pred_df)),
        "fold_raw_mae_um": float(abs_err.mean()),
        "fold_raw_rmse_um": float(np.sqrt(np.mean(signed_err ** 2))),
        "epoch_select_sec": round(res["epoch_select_sec"], 4),
        "train_or_refit_sec": round(res["train_or_refit_sec"], 4),
        "predict_sec": round(res["predict_sec"], 4),
        "total_elapsed_sec": round(total_sec, 4),
        "best_epoch": res["best_epoch"],
        "param_count": res["param_count"],
        "device": res["device"],
        "peak_cuda_alloc_mb": res["peak_cuda_alloc_mb"],
        "peak_cuda_res_mb": res["peak_cuda_res_mb"],
        "data_audit": fdata["audit"],
    }
    _atomic_write_json(out_dir / "worker_result.json", worker_res)
    print(f"M05_FOLD_PASS {args.trial_id} fold={args.fold_id} mae={worker_res['fold_raw_mae_um']:.4f} wall={total_sec:.2f}s")


if __name__ == "__main__":
    main()
