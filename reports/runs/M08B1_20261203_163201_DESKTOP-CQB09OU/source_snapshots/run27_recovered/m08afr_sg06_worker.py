"""Isolated SG06 (MultiROCKET-HYDRA) Recovery Worker (.venv-signal-hydra)."""

from __future__ import annotations

import argparse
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


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _wait_for_g08_handshake(handshake_path: Path, timeout_sec: float = 180.0) -> str:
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

    art_path = Path(spec["artifact_path"])
    art_sha = sha256_file(art_path)
    if art_sha != spec["expected_artifact_sha256"]:
        raise ValueError(f"SG06 artifact SHA-256 mismatch: {art_sha}")

    pr_npz = np.load(spec["probe_npz"])
    X_probe = np.ascontiguousarray(pr_npz["X_probe"], dtype=np.float32)
    synth_ids = np.ascontiguousarray(pr_npz["synth_id"], dtype=np.int64)

    # Load A
    t0 = time.monotonic()
    with art_path.open("rb") as f:
        model_a = pickle.load(f)
    pred_a = np.asarray(model_a.predict(X_probe), dtype=np.float64).reshape(-1)
    del model_a
    gc.collect()

    # Load B
    with art_path.open("rb") as f:
        model_b = pickle.load(f)
    pred_b = np.asarray(model_b.predict(X_probe), dtype=np.float64).reshape(-1)

    # 1 Historical replay (first 64 rows of CLEAN fold 0)
    hist_npz = np.load(spec["historical_probe_input_npz"])
    X_hist = np.ascontiguousarray(hist_npz["X_val"][:64], dtype=np.float32)
    pred_hist = np.asarray(model_b.predict(X_hist), dtype=np.float64).reshape(-1)
    probe_sec = time.monotonic() - t0

    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_a}).to_csv(attempt_dir / "probe_load_a.csv", index=False, float_format="%.17g")
    pd.DataFrame({"synth_id": synth_ids, "y_pred": pred_b}).to_csv(attempt_dir / "probe_load_b.csv", index=False, float_format="%.17g")
    pd.DataFrame({"row_idx": np.arange(len(pred_hist)), "y_pred": pred_hist}).to_csv(attempt_dir / "historical_replay.csv", index=False, float_format="%.17g")

    probe_summary = {
        "slot_id": spec["slot_id"],
        "model_id": "SG06",
        "fold_id": int(spec["fold_id"]),
        "artifact_sha256": art_sha,
        "refits_count": 0,
        "historical_replays": 1,
        "synthetic_max_abs_diff_um": float(np.max(np.abs(pred_a - pred_b))),
        "probe_wall_sec": float(probe_sec),
    }
    (attempt_dir / "probe_summary.json").write_text(json.dumps(probe_summary, indent=2), encoding="utf-8")

    # Wait for controller G08 handshake before any held-out inference
    decision = _wait_for_g08_handshake(attempt_dir / "g08_handshake.json")
    if decision != "PROCEED":
        del model_b
        gc.collect()
        sys.exit(2)

    # Label-free 17-condition held-out inference using Load B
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
        y_pred = np.asarray(model_b.predict(X_val), dtype=np.float64).reshape(-1)
        frames.append(
            pd.DataFrame(
                {
                    "slot_id": spec["slot_id"],
                    "pipeline_id": spec["pipeline_id"],
                    "model_id": "SG06",
                    "fold_id": int(spec["fold_id"]),
                    "condition": cond,
                    "source_row_id": row_ids,
                    "y_pred": y_pred,
                }
            )
        )
    out_df = pd.concat(frames, ignore_index=True)
    staged_path = attempt_dir / "staged_predictions.csv.gz"
    out_df.to_csv(staged_path, index=False, compression="gzip", float_format="%.17g")
    inf_sec = time.monotonic() - t_inf0

    inf_summary = {
        "slot_id": spec["slot_id"],
        "n_conditions": len(spec["eval_matrices"]),
        "n_rows": int(len(out_df)),
        "inference_wall_sec": float(inf_sec),
        "staged_predictions_path": str(staged_path),
        "staged_predictions_sha256": sha256_file(staged_path),
    }
    (attempt_dir / "inference_summary.json").write_text(json.dumps(inf_summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
