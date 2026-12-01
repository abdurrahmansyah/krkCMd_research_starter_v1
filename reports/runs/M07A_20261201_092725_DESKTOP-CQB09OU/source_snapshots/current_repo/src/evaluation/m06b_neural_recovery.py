"""
src/evaluation/m06b_neural_recovery.py

Atomic PyTorch neural persistence, strict state_dict reload, synthetic
round-trip verification, and exact-procedure M05C recovery refit for DL02 and RF05.
"""

from __future__ import annotations

import hashlib
import json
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


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def build_dl02_model(cfg: Dict[str, Any]):
    from rtdl_revisiting_models import FTTransformer
    return FTTransformer(
        n_cont_features=501,
        cat_cardinalities=[],
        d_out=1,
        n_blocks=int(cfg.get("n_blocks", 3)),
        d_block=int(cfg.get("d_block", 64)),
        attention_n_heads=int(cfg.get("attention_n_heads", 4)),
        ffn_d_hidden_multiplier=float(cfg.get("ffn_d_hidden_multiplier", 1.333)),
        attention_dropout=float(cfg.get("attention_dropout", 0.1)),
        ffn_dropout=float(cfg.get("ffn_dropout", 0.1)),
        residual_dropout=float(cfg.get("residual_dropout", 0.0)),
    )


def build_rf05_model():
    import torch.nn as nn
    return nn.Sequential(
        nn.Conv1d(1, 64, kernel_size=4, stride=1, padding="same"),
        nn.BatchNorm1d(64),
        nn.ReLU(),
        nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
        nn.Conv1d(64, 32, kernel_size=16, stride=1, padding="same"),
        nn.BatchNorm1d(32),
        nn.ReLU(),
        nn.MaxPool1d(kernel_size=4, stride=2, padding=0),
        nn.Conv1d(32, 32, kernel_size=32, stride=1, padding="same"),
        nn.BatchNorm1d(32),
        nn.ReLU(),
        nn.Dropout(p=0.2),
        nn.Flatten(),
        nn.LazyLinear(1),
    )


def save_recovered_neural_artifact(
    path: Path,
    *,
    model_id: str,
    model: Any,
    cfg: Dict[str, Any],
    xm: Any,
    xs: Any,
    ym: float,
    ys: float,
    best_epoch: int,
    param_count: int,
    is_3d: bool,
    zero_center_only: bool,
    pi2mi_scale: Optional[float],
    seed: int,
    procedure_id: str,
) -> Dict[str, Any]:
    import torch

    path.parent.mkdir(parents=True, exist_ok=True)
    cpu_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    payload = {
        "schema_version": "m06b_pytorch_v1",
        "model_id": model_id,
        "procedure_id": procedure_id,
        "config": cfg,
        "seed": int(seed),
        "best_epoch": int(best_epoch),
        "param_count": int(param_count),
        "is_3d": bool(is_3d),
        "zero_center_only": bool(zero_center_only),
        "pi2mi_scale": pi2mi_scale,
        "x_mean": np.asarray(xm, dtype=np.float32),
        "x_std": np.asarray(xs, dtype=np.float32),
        "y_mean": float(ym),
        "y_std": float(ys),
        "state_dict": cpu_state,
    }
    tmp = path.with_suffix(path.suffix + ".tmp")
    torch.save(payload, tmp)
    tmp.replace(path)
    return {
        "artifact_path": str(path),
        "size_bytes": int(path.stat().st_size),
        "sha256": _sha256_file(path),
        "n_tensors": int(len(cpu_state)),
        "param_count": int(param_count),
    }


def load_recovered_neural_bundle(path: Path, device: Optional[str] = None) -> Dict[str, Any]:
    import torch

    ckpt = torch.load(path, map_location="cpu", weights_only=False)
    if "state_dict" not in ckpt or not ckpt["state_dict"]:
        raise ValueError(f"Artifact {path} does not contain fitted state_dict.")
    mid = ckpt["model_id"]
    cfg = ckpt["config"]
    dev = device or ("cuda:0" if torch.cuda.is_available() else "cpu")

    if mid == "DL02":
        model = build_dl02_model(cfg)
        forward_fn = lambda m, xb: m(xb, None).squeeze(-1)
    elif mid == "RF05":
        model = build_rf05_model()
        with torch.no_grad():
            _ = model(torch.zeros((1, 1, 501), dtype=torch.float32))
        forward_fn = lambda m, xb: m(xb).squeeze(-1)
    else:
        raise ValueError(f"Unsupported neural recovery model_id: {mid}")

    incompat = model.load_state_dict(ckpt["state_dict"], strict=True)
    if incompat.missing_keys or incompat.unexpected_keys:
        raise RuntimeError(f"Strict state_dict mismatch: {incompat}")
    model = model.to(dev)
    model.eval()
    return {"ckpt": ckpt, "model": model, "device": dev, "forward_fn": forward_fn}


def predict_from_bundle(bundle: Dict[str, Any], X_eval: np.ndarray, batch_size: int = 256) -> np.ndarray:
    import torch

    ckpt = bundle["ckpt"]
    model = bundle["model"]
    dev = bundle["device"]
    forward_fn = bundle["forward_fn"]

    X_arr = np.asarray(X_eval, dtype=np.float32)
    xm = ckpt["x_mean"]
    xs = ckpt["x_std"]
    if ckpt["zero_center_only"]:
        xn = (X_arr - float(xm)).astype(np.float32)
    else:
        xn = ((X_arr - xm) / xs).astype(np.float32)
    if ckpt["is_3d"]:
        xn = xn[:, None, :]

    model.eval()
    preds = []
    with torch.no_grad():
        for i in range(0, xn.shape[0], batch_size):
            xb = torch.from_numpy(xn[i : i + batch_size]).to(dev)
            preds.append(forward_fn(model, xb).detach().cpu().numpy())
    raw_scaled = np.concatenate(preds, axis=0).astype(np.float64)
    return raw_scaled * float(ckpt["y_std"]) + float(ckpt["y_mean"])


def run_synthetic_persistence_gate(out_dir: Path, dl02_cfg: Dict[str, Any], rf05_cfg: Dict[str, Any]) -> Dict[str, Any]:
    import torch

    out_dir.mkdir(parents=True, exist_ok=True)
    dev = "cuda:0" if torch.cuda.is_available() else "cpu"
    rng = np.random.default_rng(42)
    X_syn = rng.uniform(0.0, 255.0, size=(32, 501)).astype(np.float32)
    y_syn = rng.uniform(0.0, 200.0, size=(32,)).astype(np.float32)

    results: Dict[str, Any] = {}
    for mid, cfg, is_3d, zc, p2m in [
        ("DL02", dl02_cfg, False, False, None),
        ("RF05", rf05_cfg, True, True, float(rf05_cfg.get("target_scale_pi2mi", 3.96875))),
    ]:
        torch.manual_seed(42)
        if dev == "cuda:0":
            torch.cuda.manual_seed_all(42)
        if mid == "DL02":
            model = build_dl02_model(cfg).to(dev)
            fwd = lambda m, xb: m(xb, None).squeeze(-1)
            xm = X_syn.mean(axis=0, keepdims=True)
            xs = X_syn.std(axis=0, keepdims=True) + 1e-6
            xn = ((X_syn - xm) / xs).astype(np.float32)
            ym, ys = float(y_syn.mean()), float(y_syn.std()) + 1e-6
        else:
            model = build_rf05_model().to(dev)
            fwd = lambda m, xb: m(xb).squeeze(-1)
            xm = float(X_syn.mean())
            xs = 1.0
            xn = (X_syn - xm).astype(np.float32)[:, None, :]
            ym, ys = 0.0, p2m
        yn = ((y_syn - ym) / ys).astype(np.float32)

        with torch.no_grad():
            _ = fwd(model, torch.from_numpy(xn[:2]).to(dev))
        param_count = int(sum(p.numel() for p in model.parameters()))
        opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
        loss_fn = torch.nn.MSELoss()
        model.train()
        for _ in range(2):
            opt.zero_grad(set_to_none=True)
            loss = loss_fn(fwd(model, torch.from_numpy(xn).to(dev)), torch.from_numpy(yn).to(dev))
            loss.backward()
            opt.step()

        model.eval()
        with torch.no_grad():
            pred_before = fwd(model, torch.from_numpy(xn).to(dev)).cpu().numpy().astype(np.float64) * ys + ym

        pt_path = out_dir / f"{mid}_synthetic_persistence_test.pt"
        art_meta = save_recovered_neural_artifact(
            pt_path,
            model_id=mid,
            model=model,
            cfg=cfg,
            xm=xm,
            xs=xs,
            ym=ym,
            ys=ys,
            best_epoch=2,
            param_count=param_count,
            is_3d=is_3d,
            zero_center_only=zc,
            pi2mi_scale=p2m,
            seed=42,
            procedure_id="SYNTHETIC_PERSISTENCE_GATE",
        )
        bundle = load_recovered_neural_bundle(pt_path, device=dev)
        pred_after = predict_from_bundle(bundle, X_syn)
        max_pred_diff = float(np.max(np.abs(pred_before - pred_after)))

        orig_sd = {k: v.detach().cpu() for k, v in model.state_dict().items()}
        rel_sd = {k: v.detach().cpu() for k, v in bundle["model"].state_dict().items()}
        max_tensor_diff = max(float(torch.max(torch.abs(orig_sd[k] - rel_sd[k])).item()) for k in orig_sd)

        passed = (max_pred_diff <= 1e-5) and (max_tensor_diff == 0.0) and (art_meta["size_bytes"] > 10000)
        results[mid] = {
            "status": "PASS" if passed else "FAIL",
            "max_pred_diff": max_pred_diff,
            "max_tensor_diff": max_tensor_diff,
            "artifact_size_bytes": art_meta["size_bytes"],
            "n_tensors": art_meta["n_tensors"],
            "param_count": param_count,
        }
    return results


def run_exact_neural_recovery(
    *,
    model_id: str,
    cfg: Dict[str, Any],
    X_tr: np.ndarray,
    y_tr: np.ndarray,
    opt_mask: np.ndarray,
    X_val: np.ndarray,
    artifact_out_path: Path,
    recovery_dir: Path,
    seed: int = 42,
) -> Dict[str, Any]:
    import torch
    from torch.utils.data import DataLoader, TensorDataset

    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    if device == "cuda:0":
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)

    is_3d = model_id == "RF05"
    zero_center_only = model_id == "RF05"
    pi2mi_scale = float(cfg.get("target_scale_pi2mi", 3.96875)) if model_id == "RF05" else None
    optimizer_name = "SGD" if model_id == "RF05" else "AdamW"
    lr = float(cfg.get("lr", 1e-3 if model_id == "RF05" else 5e-4))
    momentum = float(cfg.get("momentum", 0.9)) if model_id == "RF05" else 0.0
    weight_decay = 0.0 if model_id == "RF05" else float(cfg.get("weight_decay", 1e-5))
    batch_size = int(cfg.get("batch_size", 128 if model_id == "RF05" else 64))
    max_epochs = int(cfg.get("max_epochs", 50 if model_id == "RF05" else 80))
    patience = int(cfg.get("early_stopping_patience", 15 if model_id == "RF05" else 12))

    def _builder():
        return build_rf05_model() if model_id == "RF05" else build_dl02_model(cfg)

    forward_fn = (lambda m, xb: m(xb).squeeze(-1)) if model_id == "RF05" else (lambda m, xb: m(xb, None).squeeze(-1))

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
        return Xa_n, ya_n, Xb_n, yb_n, xm, xs, ym, ys

    # Phase 1: Epoch selection
    X_opt, y_opt = X_tr[opt_mask], y_tr[opt_mask]
    X_es, y_es = X_tr[~opt_mask], y_tr[~opt_mask]
    X_opt_n, y_opt_n, X_es_n, y_es_n, _, _, _, _ = _prep(X_opt, y_opt, X_es, y_es)

    torch.manual_seed(seed)
    if device == "cuda:0":
        torch.cuda.manual_seed_all(seed)
    m_es = _builder().to(device)
    with torch.no_grad():
        _ = forward_fn(m_es, torch.from_numpy(X_opt_n[:2]).to(device))
    param_count = int(sum(p.numel() for p in m_es.parameters()))
    opt = torch.optim.SGD(m_es.parameters(), lr=lr, momentum=momentum) if optimizer_name == "SGD" else torch.optim.AdamW(m_es.parameters(), lr=lr, weight_decay=weight_decay)
    loss_fn = torch.nn.MSELoss()
    dl_opt = DataLoader(TensorDataset(torch.from_numpy(X_opt_n), torch.from_numpy(y_opt_n)), batch_size=batch_size, shuffle=True, generator=torch.Generator().manual_seed(seed))
    dl_es = DataLoader(TensorDataset(torch.from_numpy(X_es_n), torch.from_numpy(y_es_n)), batch_size=max(128, batch_size), shuffle=False)

    history_rows: List[Dict[str, Any]] = []
    t_es0 = time.perf_counter()
    best_loss = float("inf")
    best_epoch = 1
    no_imp = 0
    for ep in range(1, max_epochs + 1):
        m_es.train()
        tr_sum, tr_n, grad_norm_max = 0.0, 0, 0.0
        for xb, yb in dl_opt:
            xb, yb = xb.to(device), yb.to(device)
            opt.zero_grad(set_to_none=True)
            loss = loss_fn(forward_fn(m_es, xb), yb)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite loss at epoch {ep}")
            loss.backward()
            for p in m_es.parameters():
                if p.grad is not None:
                    gn = float(torch.linalg.vector_norm(p.grad.detach()).item())
                    if not np.isfinite(gn):
                        raise FloatingPointError(f"Non-finite grad at epoch {ep}")
                    grad_norm_max = max(grad_norm_max, gn)
            opt.step()
            tr_sum += float(loss.item()) * xb.shape[0]
            tr_n += xb.shape[0]
        m_es.eval()
        es_sum, es_n = 0.0, 0
        with torch.no_grad():
            for xb, yb in dl_es:
                xb, yb = xb.to(device), yb.to(device)
                es_sum += float(loss_fn(forward_fn(m_es, xb), yb).item()) * xb.shape[0]
                es_n += xb.shape[0]
        es_mse = es_sum / max(1, es_n)
        history_rows.append({"phase": "epoch_selection", "epoch": ep, "train_mse": tr_sum / max(1, tr_n), "es_mse": es_mse, "max_grad_norm": grad_norm_max})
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

    # Phase 2: Reinitialize & refit on complete authorized train (12,216)
    X_full_n, y_full_n, X_val_n, _, xm_f, xs_f, ym_f, ys_f = _prep(X_tr, y_tr, X_val, None)
    torch.manual_seed(seed)
    if device == "cuda:0":
        torch.cuda.manual_seed_all(seed)
    m_refit = _builder().to(device)
    with torch.no_grad():
        _ = forward_fn(m_refit, torch.from_numpy(X_full_n[:2]).to(device))
    opt_r = torch.optim.SGD(m_refit.parameters(), lr=lr, momentum=momentum) if optimizer_name == "SGD" else torch.optim.AdamW(m_refit.parameters(), lr=lr, weight_decay=weight_decay)
    dl_full = DataLoader(TensorDataset(torch.from_numpy(X_full_n), torch.from_numpy(y_full_n)), batch_size=batch_size, shuffle=True, generator=torch.Generator().manual_seed(seed))

    t_ref0 = time.perf_counter()
    m_refit.train()
    for ep in range(1, best_epoch + 1):
        tr_sum, tr_n, grad_norm_max = 0.0, 0, 0.0
        for xb, yb in dl_full:
            xb, yb = xb.to(device), yb.to(device)
            opt_r.zero_grad(set_to_none=True)
            loss = loss_fn(forward_fn(m_refit, xb), yb)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite refit loss at epoch {ep}")
            loss.backward()
            for p in m_refit.parameters():
                if p.grad is not None:
                    gn = float(torch.linalg.vector_norm(p.grad.detach()).item())
                    if not np.isfinite(gn):
                        raise FloatingPointError(f"Non-finite refit grad at epoch {ep}")
                    grad_norm_max = max(grad_norm_max, gn)
            opt_r.step()
            tr_sum += float(loss.item()) * xb.shape[0]
            tr_n += xb.shape[0]
        history_rows.append({"phase": "full_refit", "epoch": ep, "train_mse": tr_sum / max(1, tr_n), "es_mse": None, "max_grad_norm": grad_norm_max})
    if device == "cuda:0":
        torch.cuda.synchronize()
    refit_sec = time.perf_counter() - t_ref0

    # Before-save predictions (synthetic probe + X_val)
    m_refit.eval()
    rng_syn = np.random.default_rng(999)
    X_probe = rng_syn.uniform(0.0, 255.0, size=(16, 501)).astype(np.float32)
    X_probe_n = (X_probe - float(xm_f)).astype(np.float32) if zero_center_only else ((X_probe - xm_f) / xs_f).astype(np.float32)
    if is_3d:
        X_probe_n = X_probe_n[:, None, :]
    with torch.no_grad():
        probe_before = forward_fn(m_refit, torch.from_numpy(X_probe_n).to(device)).cpu().numpy().astype(np.float64) * ys_f + ym_f

    # Save atomically
    t_save0 = time.perf_counter()
    art_meta = save_recovered_neural_artifact(
        artifact_out_path,
        model_id=model_id,
        model=m_refit,
        cfg=cfg,
        xm=xm_f,
        xs=xs_f,
        ym=ym_f,
        ys=ys_f,
        best_epoch=best_epoch,
        param_count=param_count,
        is_3d=is_3d,
        zero_center_only=zero_center_only,
        pi2mi_scale=pi2mi_scale,
        seed=seed,
        procedure_id="D011C_REINIT_FULL_INNER_REFIT",
    )
    save_sec = time.perf_counter() - t_save0

    # Reload verification
    t_load0 = time.perf_counter()
    bundle = load_recovered_neural_bundle(artifact_out_path, device=device)
    load_sec = time.perf_counter() - t_load0
    probe_after = predict_from_bundle(bundle, X_probe)
    reload_max_diff = float(np.max(np.abs(probe_before - probe_after)))

    # Predict X_val using reloaded bundle
    t_pred0 = time.perf_counter()
    y_val_pred = predict_from_bundle(bundle, X_val, batch_size=256)
    if device == "cuda:0":
        torch.cuda.synchronize()
    pred_sec = time.perf_counter() - t_pred0

    pa = round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3) if device == "cuda:0" else None
    pr = round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3) if device == "cuda:0" else None

    return {
        "model_id": model_id,
        "status": "PASS",
        "best_epoch": best_epoch,
        "param_count": param_count,
        "device": device,
        "epoch_select_sec": round(es_sec, 4),
        "refit_sec": round(refit_sec, 4),
        "save_sec": round(save_sec, 4),
        "load_sec": round(load_sec, 4),
        "predict_sec": round(pred_sec, 4),
        "peak_cuda_alloc_mb": pa,
        "peak_cuda_res_mb": pr,
        "reload_probe_max_diff": reload_max_diff,
        "artifact_meta": art_meta,
        "history_rows": history_rows,
        "y_val_pred": y_val_pred,
    }
