"""Isolated FM03 (TabICLv2) Recovery Worker (.venv-foundation, local checkpoint only)."""

from __future__ import annotations

import argparse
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


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _wait_for_g08_handshake(handshake_path: Path, timeout_sec: float = 300.0) -> str:
    t0 = time.monotonic()
    while (time.monotonic() - t0) < timeout_sec:
        if handshake_path.is_file():
            data = json.loads(handshake_path.read_text(encoding="utf-8"))
            dec = str(data.get("decision", "")).upper()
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

    import torch
    from tabicl import TabICLRegressor

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA required for FM03 recovery")
    torch.cuda.init()
    torch.cuda.reset_peak_memory_stats(0)

    ckpt_path = Path(spec["checkpoint_path"])
    ckpt_sha = sha256_file(ckpt_path)
    if not ckpt_path.is_file() or ckpt_sha != spec["expected_checkpoint_sha256"]:
        raise ValueError(f"TabICLv2 checkpoint missing or SHA-256 mismatch: {ckpt_sha}")

    cfg = dict(spec["config"])
    # Enforce frozen D-025D config
    assert cfg.get("use_amp") == "auto", "use_amp must be 'auto'"
    assert cfg.get("offload_mode") == "cpu", "offload_mode must be 'cpu'"
    assert int(cfg.get("batch_size", 0)) == 1, "batch_size must be 1"
    assert int(cfg.get("n_estimators", 0)) == 16, "n_estimators must be 16"
    assert cfg.get("use_fa3") is False, "use_fa3 must be False"
    assert int(cfg.get("random_state", -1)) == 42, "random_state must be 42"
    assert cfg.get("allow_auto_download") is False, "allow_auto_download must be False"

    pr_npz = np.load(spec["probe_npz"])
    X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
    synth_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)

    ctx_npz = np.load(spec["context_path"])
    X_tr = np.ascontiguousarray(ctx_npz["X_tr_full"], dtype=np.float32)
    y_tr = np.ascontiguousarray(ctx_npz["y_tr_full"], dtype=np.float64)

    def _build_and_probe(build_idx: int):
        t_b0 = time.monotonic()
        reg = TabICLRegressor(
            n_estimators=16,
            batch_size=1,
            offload_mode="cpu",
            use_amp="auto",
            use_fa3=False,
            random_state=42,
            model_path=str(ckpt_path),
            allow_auto_download=False,
            device="cuda",
        )
        reg.fit(X_tr, y_tr)
        pred = np.asarray(reg.predict(X_probe), dtype=np.float64).reshape(-1)
        return reg, pred, time.monotonic() - t_b0

    t0 = time.monotonic()
    # Context A -> probe -> release
    reg_a, pred_a, t_ctx_a = _build_and_probe(1)
    del reg_a
    gc.collect()
    torch.cuda.empty_cache()

    # Context B -> probe -> KEEP ALIVE through controller G08 & held-out inference!
    reg_b, pred_b, t_ctx_b = _build_and_probe(2)
    probe_sec = time.monotonic() - t0
    peak_vram_mib = float(torch.cuda.max_memory_allocated(0) / (1024.0 ** 2))

    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_a}).to_csv(attempt_dir / "probe_context_a.csv", index=False, float_format="%.17g")
    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_b}).to_csv(attempt_dir / "probe_context_b.csv", index=False, float_format="%.17g")

    probe_summary = {
        "slot_id": spec["slot_id"],
        "model_id": "FM03",
        "fold_id": int(spec["fold_id"]),
        "checkpoint_sha256": ckpt_sha,
        "context_constructions": 2,
        "context_b_kept_alive": True,
        "device": "cuda",
        "config": cfg,
        "context_a_sec": float(t_ctx_a),
        "context_b_sec": float(t_ctx_b),
        "probe_wall_sec": float(probe_sec),
        "peak_vram_delta_mib": peak_vram_mib,
        "context_max_abs_diff_um": float(np.max(np.abs(pred_a - pred_b))),
    }
    (attempt_dir / "probe_summary.json").write_text(json.dumps(probe_summary, indent=2), encoding="utf-8")

    # Wait for controller G08 handshake while Context B stays alive
    decision = _wait_for_g08_handshake(attempt_dir / "g08_handshake.json")
    if decision != "PROCEED":
        del reg_b
        gc.collect()
        torch.cuda.empty_cache()
        sys.exit(2)

    # Label-free 17-condition held-out inference using live Context B
    t_inf0 = time.monotonic()
    frames: List[pd.DataFrame] = []
    for item in spec["eval_matrices"]:
        cond = item["condition"]
        ep = Path(item["path"])
        with np.load(ep) as d:
            for forbidden in ("y", "y_true", "target", "label", "width_um"):
                if forbidden in d.files:
                    raise ValueError(f"Forbidden label key {forbidden} in {ep}")
            X_val = np.ascontiguousarray(d["X_val"], dtype=np.float32)
            row_ids = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
        y_pred = np.asarray(reg_b.predict(X_val), dtype=np.float64).reshape(-1)
        frames.append(
            pd.DataFrame(
                {
                    "slot_id": spec["slot_id"],
                    "pipeline_id": spec["pipeline_id"],
                    "model_id": "FM03",
                    "fold_id": int(spec["fold_id"]),
                    "condition": cond,
                    "source_row_id": row_ids,
                    "y_pred": y_pred,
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
    peak_vram_total_mib = float(torch.cuda.max_memory_allocated(0) / (1024.0 ** 2))

    inf_summary = {
        "slot_id": spec["slot_id"],
        "n_conditions": len(spec["eval_matrices"]),
        "n_rows": int(len(out_df)),
        "inference_wall_sec": float(inf_sec),
        "peak_vram_delta_mib": peak_vram_total_mib,
        "staged_predictions_path": str(staged_path),
        "staged_predictions_sha256": sha256_file(staged_path),
    }
    (attempt_dir / "inference_summary.json").write_text(json.dumps(inf_summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
