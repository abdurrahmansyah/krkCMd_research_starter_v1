"""M08A-FR Target-Scoring Worker (joins staged predictions with canonical y_val by source_row_id)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Dict

import numpy as np
import pandas as pd


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def score_staged_predictions(
    staged_csv_gz: Path,
    target_npz_path: Path,
    scored_csv_gz: Path,
    score_json_path: Path,
) -> Dict[str, Any]:
    raw_df = pd.read_csv(staged_csv_gz, float_precision="round_trip")
    if "y_pred" in raw_df.columns and "y_pred_raw_um" not in raw_df.columns:
        raw_df["y_pred_raw_um"] = raw_df["y_pred"].astype(np.float64)

    with np.load(target_npz_path) as d:
        ref_ids = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
        ref_y = np.ascontiguousarray(d["y_val"], dtype=np.float64)

    ref_df = pd.DataFrame({"source_row_id": ref_ids, "y_true_um": ref_y})
    merged = raw_df.merge(ref_df, on="source_row_id", how="inner")
    if len(merged) != len(raw_df):
        raise ValueError(f"Scoring join cardinality mismatch: {len(merged)} != {len(raw_df)}")

    raw_vals = merged["y_pred_raw_um"].to_numpy(dtype=np.float64)
    if not np.all(np.isfinite(raw_vals)):
        raise ValueError("Non-finite predictions detected during scoring")
    merged["y_pred_nonnegative_um"] = np.maximum(0.0, raw_vals)

    scored_csv_gz.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(scored_csv_gz, index=False, compression="gzip", float_format="%.17g")
    scored_sha = sha256_file(scored_csv_gz)

    y_true = merged["y_true_um"].to_numpy(dtype=np.float64)
    rmse_raw = float(np.sqrt(np.mean((raw_vals - y_true) ** 2)))
    mae_raw = float(np.mean(np.abs(raw_vals - y_true)))
    nonneg_vals = merged["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
    rmse_nonneg = float(np.sqrt(np.mean((nonneg_vals - y_true) ** 2)))
    mae_nonneg = float(np.mean(np.abs(nonneg_vals - y_true)))

    summary = {
        "status": "COMPLETE",
        "n_scored_rows": int(len(merged)),
        "scored_predictions_path": str(scored_csv_gz),
        "scored_predictions_sha256": scored_sha,
        "overall_rmse_raw": rmse_raw,
        "overall_mae_raw": mae_raw,
        "overall_rmse_nonneg": rmse_nonneg,
        "overall_mae_nonneg": mae_nonneg,
    }
    score_json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--staged-csv", required=True)
    parser.add_argument("--target-npz", required=True)
    parser.add_argument("--scored-csv", required=True)
    parser.add_argument("--score-json", required=True)
    args = parser.parse_args()
    score_staged_predictions(
        Path(args.staged_csv),
        Path(args.target_npz),
        Path(args.scored_csv),
        Path(args.score_json),
    )


if __name__ == "__main__":
    main()
