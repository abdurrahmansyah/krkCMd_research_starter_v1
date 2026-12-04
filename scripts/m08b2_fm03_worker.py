"""Isolated M08B2 FM03 (TabICLv2) Context Construction & Label-Free LOSO Inference Worker (.venv-foundation)."""

from __future__ import annotations

import argparse
import datetime as dt
import gc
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

    import torch
    from tabicl import TabICLRegressor

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA required for FM03")
    torch.cuda.init()
    torch.cuda.reset_peak_memory_stats(0)

    ckpt_path = Path(spec["checkpoint_path"])
    ckpt_sha = sha256_file(ckpt_path)
    if not ckpt_path.is_file() or ckpt_sha != spec["expected_checkpoint_sha256"]:
        raise ValueError(f"Checkpoint missing or SHA-256 mismatch: {ckpt_sha}")

    cfg = dict(spec["config"])
    assert cfg.get("use_amp") == "auto" and cfg.get("offload_mode") == "cpu"
    assert int(cfg.get("batch_size", 0)) == 1 and int(cfg.get("n_estimators", 0)) == 16
    assert cfg.get("use_fa3") is False and int(cfg.get("random_state", -1)) == 42 and cfg.get("allow_auto_download") is False

    with np.load(spec["fit_npz_path"]) as tr_npz:
        X_tr = np.ascontiguousarray(tr_npz["X_tr_clean"], dtype=np.float32)
        y_tr = np.ascontiguousarray(tr_npz["y_tr_clean"], dtype=np.float64)
    if array_sha256(X_tr) != spec["expected_fit_x_sha256"] or array_sha256(y_tr) != spec["expected_fit_y_sha256"]:
        raise ValueError("Fitting X/y SHA-256 mismatch")

    with np.load(spec["probe_npz_path"]) as pr_npz:
        X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
        synth_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)
    if array_sha256(X_probe) != spec["expected_probe_sha256"]:
        raise ValueError("Synthetic probe SHA-256 mismatch")

    def _build_ctx(label: str):
        t_b = time.monotonic()
        _ev("CONTEXT_STARTED", label)
        reg = TabICLRegressor(
            n_estimators=16, batch_size=1, offload_mode="cpu", use_amp="auto",
            use_fa3=False, random_state=42, model_path=str(ckpt_path), allow_auto_download=False, device="cuda",
        )
        reg.fit(X_tr, y_tr)
        _ev("CONTEXT_RETURNED", label)
        _ev("PROBE_CALL_STARTED", f"{label}1")
        p1 = np.asarray(reg.predict(X_probe), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", f"{label}1")
        _ev("PROBE_CALL_STARTED", f"{label}2")
        p2 = np.asarray(reg.predict(X_probe), dtype=np.float64).reshape(-1)
        _ev("PROBE_CALL_COMPLETED", f"{label}2")
        return reg, p1, p2, time.monotonic() - t_b

    t0 = time.monotonic()
    reg_a, a1, a2, t_a = _build_ctx("A")
    del reg_a
    gc.collect()
    torch.cuda.empty_cache()

    reg_b, b1, b2, t_b = _build_ctx("B")
    probe_sec = time.monotonic() - t0
    peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
    peak_cuda_reserved_mb = float(torch.cuda.max_memory_reserved(0) / (1024 ** 2))

    for name, arr in (("A1", a1), ("A2", a2), ("B1", b1), ("B2", b2)):
        pd.DataFrame({"synth_id": synth_ids, "y_pred": arr}).to_csv(attempt_dir / f"probe_{name}.csv", index=False, float_format="%.17g")

    (attempt_dir / "probe_summary.json").write_text(
        json.dumps(
            {
                "run_id": spec["run_id"], "attempt_id": spec["attempt_id"], "slot_id": spec["slot_id"],
                "pipeline_id": spec["pipeline_id"], "model_id": "FM03", "fold_id": int(spec["fold_id"]),
                "heldout_series": spec["heldout_series"], "checkpoint_sha256": ckpt_sha,
                "context_constructions": 2, "context_b_kept_alive": True,
                "designated_context_id": f"FM03_L{spec['fold_id']}_CONTEXT_B", "device": "cuda", "config": cfg,
                "context_a_sec": float(t_a), "context_b_sec": float(t_b), "probe_wall_sec": float(probe_sec),
                "peak_cuda_alloc_mb": peak_cuda_alloc_mb, "peak_cuda_reserved_mb": peak_cuda_reserved_mb,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    decision = _wait_and_verify_g08_token(attempt_dir / "g08_handshake.json", spec)
    if decision != "PROCEED":
        del reg_b
        gc.collect()
        torch.cuda.empty_cache()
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
        y_pred = np.asarray(reg_b.predict(X_val), dtype=np.float64).reshape(-1)
        frames.append(
            pd.DataFrame(
                {
                    "run_id": spec["run_id"], "attempt_id": spec["attempt_id"], "protocol_id": "M08B2_LOSO",
                    "model_id": "FM03", "pipeline_id": spec["pipeline_id"], "role_id": spec["role_id"],
                    "fold_id": int(spec["fold_id"]), "heldout_series": spec["heldout_series"],
                    "condition_id": cond, "source_row_id": row_ids, "y_pred_raw_um": y_pred,
                }
            )
        )
    del reg_b
    gc.collect()
    torch.cuda.empty_cache()

    out_df = pd.concat(frames, ignore_index=True)
    staged_path = attempt_dir / "staged_predictions.csv.gz"
    out_df.to_csv(staged_path, index=False, compression="gzip", float_format="%.17g")
    inf_sec = time.monotonic() - t_inf0

    (attempt_dir / "inference_summary.json").write_text(
        json.dumps(
            {
                "slot_id": spec["slot_id"], "n_conditions": len(spec["eval_matrices"]), "n_rows": int(len(out_df)),
                "inference_wall_sec": float(inf_sec),
                "peak_cuda_alloc_mb": float(torch.cuda.max_memory_allocated(0) / (1024 ** 2)),
                "peak_cuda_reserved_mb": float(torch.cuda.max_memory_reserved(0) / (1024 ** 2)),
                "staged_predictions_sha256": sha256_file(staged_path),
            },
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
