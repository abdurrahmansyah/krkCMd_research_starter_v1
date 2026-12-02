"""Separate target-scoring worker for M08A-C (joins raw predictions with MANwidth by source_row_id)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Dict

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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    raw_df = pd.read_csv(spec["raw_predictions_csv"], float_precision="round_trip")
    target_npz = np.load(spec["target_reference_npz_path"])
    ref_ids = np.ascontiguousarray(target_npz["source_row_id"], dtype=np.int64)
    ref_y = np.ascontiguousarray(target_npz["y_val"], dtype=np.float64)

    if array_sha256(ref_ids) != spec["expected_val_ids_sha256"]:
        raise ValueError("Target reference IDs hash mismatch")
    if array_sha256(ref_y) != spec["expected_y_val_sha256"]:
        raise ValueError("Target reference y_val hash mismatch")

    ref_df = pd.DataFrame({"source_row_id": ref_ids, "y_true_um": ref_y})
    merged = raw_df.merge(ref_df, on="source_row_id", how="inner")
    if len(merged) != len(raw_df):
        raise ValueError(f"Scoring join cardinality mismatch: {len(merged)} != {len(raw_df)}")

    raw_vals = merged["y_pred_raw_um"].to_numpy(dtype=np.float64)
    merged["y_pred_nonnegative_um"] = np.maximum(0.0, raw_vals)

    out_csv = Path(spec["scored_predictions_csv"])
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(out_csv, index=False, compression="gzip", float_format="%.17g")

    out_json = Path(spec["score_worker_json"])
    out_json.write_text(
        json.dumps({
            "status": "COMPLETE",
            "n_scored_rows": int(len(merged)),
            "scored_predictions_sha256": sha256_file(out_csv),
        }, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
