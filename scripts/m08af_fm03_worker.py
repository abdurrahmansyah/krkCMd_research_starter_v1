"""Isolated FM03 (TabICLv2) Synthetic Technical Diagnostic Worker (.venv-foundation, local checkpoint only)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _guard_synthetic_only(spec: Dict[str, Any]) -> None:
    for p_str in [spec.get("fit_npz", ""), spec.get("probe_npz", ""), spec.get("context_path", "")]:
        if any(bad in str(p_str) for bad in ["krkCMd_table", "M08A_2026", "M08AC_2026", "eval_matrices"]):
            raise ValueError(f"Actual scientific path forbidden in synthetic diagnostic worker: {p_str}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    _guard_synthetic_only(spec)

    import torch
    from tabicl import TabICLRegressor

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA required for FM03 synthetic diagnostic")
    torch.cuda.init()
    torch.cuda.reset_peak_memory_stats(0)

    jid = spec["job_id"]
    mode = spec["diagnostic_mode"]
    cfg = dict(spec["config"])
    ckpt_path = Path(spec["checkpoint_path"])
    if not ckpt_path.is_file() or sha256_file(ckpt_path) != spec["checkpoint_sha256"]:
        raise ValueError("Local TabICLv2 checkpoint missing or SHA-256 mismatch")

    use_amp = False if "amp_disabled" in mode else cfg.get("use_amp", "auto")
    pr_npz = np.load(spec["probe_npz"])
    X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
    pr_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)
    if array_sha256(X_probe) != spec["expected_probe_sha256"]:
        raise ValueError("Synthetic probe hash mismatch")

    ctx_path = Path(spec["context_path"])
    records: List[Dict[str, Any]] = []
    n_ctx = 0
    n_preds = 0
    t_ctx_sec = 0.0
    t_pred_sec = 0.0

    def _rec_preds(submode: str, rep_id: int, y_arr: np.ndarray, ctx_sha: str) -> None:
        nonlocal n_preds
        n_preds += 1
        for i in range(len(pr_ids)):
            records.append({
                "job_id": jid, "model_id": "FM03", "diagnostic_mode": submode,
                "synthetic_input_tier": spec["tier"], "synthetic_probe_id": int(pr_ids[i]),
                "repeat_id": rep_id, "artifact_or_context_id": ctx_sha,
                "prediction_value": float(y_arr[i]), "prediction_dtype": str(y_arr.dtype),
                "use_amp": str(use_amp), "units_contract": "synthetic_um_equiv",
            })

    def _build_est():
        return TabICLRegressor(
            n_estimators=int(cfg.get("n_estimators", 16)),
            batch_size=int(cfg.get("batch_size", 1)),
            offload_mode=cfg.get("offload_mode", "cpu"),
            use_amp=use_amp,
            use_fa3=bool(cfg.get("use_fa3", False)),
            random_state=int(cfg.get("random_state", 42)),
            model_path=str(ckpt_path),
            allow_auto_download=False,
        )

    if mode in {"amp_auto_repeatability_and_persist", "amp_disabled_repeatability_and_persist"}:
        fit_npz = np.load(spec["fit_npz"])
        X_fit = np.ascontiguousarray(fit_npz["X_fit"], dtype=np.float32)
        y_fit = np.ascontiguousarray(fit_npz["y_fit"], dtype=np.float64)
        if array_sha256(X_fit) != spec["expected_fit_sha256"]:
            raise ValueError("Synthetic fit hash mismatch")

        t0 = time.perf_counter()
        est = _build_est()
        est.fit(X_fit, y_fit)
        torch.cuda.synchronize()
        t_ctx_sec = time.perf_counter() - t0
        n_ctx = 1

        ctx_path.parent.mkdir(parents=True, exist_ok=True)
        np.savez(ctx_path, X_fit=X_fit, y_fit=y_fit, use_amp=np.array(str(use_amp)))
        ctx_sha = sha256_file(ctx_path)

        t1 = time.perf_counter()
        for r in range(3):
            yp = np.asarray(est.predict(X_probe)).reshape(-1)
            torch.cuda.synchronize()
            _rec_preds("orig", r, yp, ctx_sha)
        t_pred_sec = time.perf_counter() - t1

    elif mode in {"amp_auto_context_reconstruction", "amp_disabled_context_reconstruction"}:
        ctx_sha = sha256_file(ctx_path)
        cd = np.load(ctx_path)
        X_fit = np.ascontiguousarray(cd["X_fit"], dtype=np.float32)
        y_fit = np.ascontiguousarray(cd["y_fit"], dtype=np.float64)

        t0 = time.perf_counter()
        est = _build_est()
        est.fit(X_fit, y_fit)
        torch.cuda.synchronize()
        t_ctx_sec = time.perf_counter() - t0
        n_ctx = 1

        t1 = time.perf_counter()
        for r in range(3):
            yp = np.asarray(est.predict(X_probe)).reshape(-1)
            torch.cuda.synchronize()
            _rec_preds("reconstructed", r, yp, ctx_sha)
        t_pred_sec = time.perf_counter() - t1

    elif mode in {"tier_r_amp_auto_resource_and_repeat", "tier_r_amp_disabled_resource_and_repeat"}:
        fit_npz = np.load(spec["fit_npz"])
        X_fit = np.ascontiguousarray(fit_npz["X_fit"], dtype=np.float32)
        y_fit = np.ascontiguousarray(fit_npz["y_fit"], dtype=np.float64)

        t0 = time.perf_counter()
        est1 = _build_est()
        est1.fit(X_fit, y_fit)
        torch.cuda.synchronize()
        t_ctx_sec = time.perf_counter() - t0
        n_ctx = 1
        ctx_path.parent.mkdir(parents=True, exist_ok=True)
        np.savez(ctx_path, X_fit=X_fit, y_fit=y_fit, use_amp=np.array(str(use_amp)))
        ctx_sha = sha256_file(ctx_path)

        t1 = time.perf_counter()
        for r in range(2):
            yp = np.asarray(est1.predict(X_probe)).reshape(-1)
            torch.cuda.synchronize()
            _rec_preds("orig", r, yp, ctx_sha)

        # Reconstruct context from persisted bundle
        cd = np.load(ctx_path)
        est2 = _build_est()
        est2.fit(np.ascontiguousarray(cd["X_fit"], dtype=np.float32), np.ascontiguousarray(cd["y_fit"], dtype=np.float64))
        torch.cuda.synchronize()
        n_ctx = 2
        for r in range(2):
            yp2 = np.asarray(est2.predict(X_probe)).reshape(-1)
            torch.cuda.synchronize()
            _rec_preds("reconstructed", r, yp2, ctx_sha)
        t_pred_sec = time.perf_counter() - t1

    peak_alloc = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
    peak_res = float(torch.cuda.max_memory_reserved(0) / (1024 ** 2))

    pred_out = Path(spec["predictions_csv"])
    pred_out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_csv(pred_out, index=False, compression="gzip", float_format="%.17g")

    Path(spec["worker_json"]).write_text(
        json.dumps({
            "status": "COMPLETE", "job_id": jid, "model_id": "FM03", "use_amp": str(use_amp),
            "n_ctx": n_ctx, "n_preds": n_preds, "ctx_sec": t_ctx_sec, "predict_sec": t_pred_sec,
            "peak_cuda_alloc_mb": peak_alloc, "peak_cuda_res_mb": peak_res,
            "context_sha256": sha256_file(ctx_path),
        }, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
