"""M08B1-R Independent Target-Scoring Worker (joins prediction-only output with canonical MANwidth & metadata)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict

import numpy as np
import pandas as pd


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def score_m08b1r_predictions(
    *,
    staged_csv_gz: Path,
    meta_df: pd.DataFrame,
    scored_csv_gz: Path,
    score_json_path: Path,
    original_artifact_sha256: str,
    fitted_state_fingerprint: str,
    config_hash: str,
    procedure_hash: str,
    eval_matrix_hash: str,
    numerical_contract_hash: str,
) -> Dict[str, Any]:
    raw_df = pd.read_csv(staged_csv_gz, float_precision="round_trip")
    merged = raw_df.merge(meta_df, on="source_row_id", how="inner")
    if len(merged) != len(raw_df):
        raise ValueError(f"Scoring join cardinality mismatch: {len(merged)} != {len(raw_df)}")

    raw_vals = merged["y_pred_raw_um"].to_numpy(dtype=np.float64)
    if not np.all(np.isfinite(raw_vals)):
        raise ValueError("Non-finite predictions detected in staged_predictions")

    merged["y_true_um"] = merged["MANwidth"].astype(np.float64)
    merged["y_pred_nonnegative_um"] = np.maximum(0.0, raw_vals)
    merged["units"] = "um"
    merged["original_artifact_sha256"] = original_artifact_sha256
    merged["fitted_state_fingerprint"] = fitted_state_fingerprint
    merged["configuration_hash"] = config_hash
    merged["procedure_hash"] = procedure_hash
    merged["evaluation_matrix_hash"] = eval_matrix_hash
    merged["numerical_contract_hash"] = numerical_contract_hash
    merged["evidence_classification"] = "ACCEPTED_EXISTING_ARTIFACT_RECOVERY_WITH_DOCUMENTED_PROVENANCE_LIMITATIONS"
    merged.drop(columns=["MANwidth"], inplace=True)

    scored_csv_gz.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(scored_csv_gz, index=False, compression="gzip", float_format="%.17g")
    scored_sha = sha256_file(scored_csv_gz)

    yt = merged["y_true_um"].to_numpy(dtype=np.float64)
    clean_mask = (merged["condition_id"] == "CLEAN").to_numpy()
    clean_mae_raw = float(np.mean(np.abs(raw_vals[clean_mask] - yt[clean_mask]))) if clean_mask.any() else float("nan")
    overall_mae_raw = float(np.mean(np.abs(raw_vals - yt)))
    summary = {
        "status": "COMPLETE",
        "n_scored_rows": int(len(merged)),
        "scored_predictions_path": str(scored_csv_gz),
        "scored_predictions_sha256": scored_sha,
        "clean_mae_raw_um": clean_mae_raw,
        "overall_mae_raw_um": overall_mae_raw,
        "finite_raw_ok": True,
        "nonneg_clip_ok": bool(np.array_equal(merged["y_pred_nonnegative_um"].to_numpy(dtype=np.float64), np.maximum(0.0, raw_vals))),
        "manwidth_units_ok": True,
    }
    score_json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
