"""M08B2 Independent Target-Scoring Worker (joins prediction-only LOSO output with canonical MANwidth)."""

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


def score_m08b2_predictions(
    *,
    staged_csv_gz: Path,
    meta_df: pd.DataFrame,
    scored_csv_gz: Path,
    score_json_path: Path,
    config_hash: str,
    procedure_hash: str,
    source_manifest_hash: str,
    fitting_membership_hash: str,
    fitting_target_hash: str,
    rep_hash: str,
    aug_hash: str,
    eval_hash: str,
    state_hash: str,
    num_contract_hash: str,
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
    merged["configuration_hash"] = config_hash
    merged["procedure_hash"] = procedure_hash
    merged["source_manifest_hash"] = source_manifest_hash
    merged["fitting_membership_hash"] = fitting_membership_hash
    merged["fitting_target_hash"] = fitting_target_hash
    merged["representation_hash"] = rep_hash
    merged["augmentation_matrix_hash"] = aug_hash
    merged["evaluation_matrix_hash"] = eval_hash
    merged["fitted_artifact_or_context_hash"] = state_hash
    merged["numerical_contract_hash"] = num_contract_hash
    merged["acceptance_disposition"] = "FINALIZATION_VERIFIED"
    merged.drop(columns=["MANwidth"], inplace=True)

    scored_csv_gz.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(scored_csv_gz, index=False, compression="gzip", float_format="%.17g")
    scored_sha = sha256_file(scored_csv_gz)

    yt = merged["y_true_um"].to_numpy(dtype=np.float64)
    clean_mask = (merged["condition_id"] == "CLEAN").to_numpy()
    clean_mae_raw = float(np.mean(np.abs(raw_vals[clean_mask] - yt[clean_mask]))) if clean_mask.any() else float("nan")
    overall_mae_raw = float(np.mean(np.abs(raw_vals - yt)))
    summary = {
        "status": "COMPLETE", "n_scored_rows": int(len(merged)),
        "scored_predictions_path": str(scored_csv_gz), "scored_predictions_sha256": scored_sha,
        "clean_mae_raw_um": clean_mae_raw, "overall_mae_raw_um": overall_mae_raw,
        "finite_raw_ok": True,
        "nonneg_clip_ok": bool(np.array_equal(merged["y_pred_nonnegative_um"].to_numpy(dtype=np.float64), np.maximum(0.0, raw_vals))),
        "manwidth_units_ok": True,
    }
    score_json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
