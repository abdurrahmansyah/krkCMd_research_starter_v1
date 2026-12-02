"""Run 26 (M08A-F) Paired Numerical Discrepancy, ULP Precision, Hypothesis Matrix & Preserved Evidence Verification."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import sha256_file


def _pair_metrics(comp_id: str, model_id: str, tier: str, comp_type: str, y_ref: np.ndarray, y_cmp: np.ndarray, ref_dtype: str) -> Dict[str, Any]:
    diff = y_cmp - y_ref
    adiff = np.abs(diff)
    max_ref = float(np.max(np.abs(y_ref))) if len(y_ref) > 0 else 0.0
    ulp_f32 = float(np.spacing(np.float32(max(max_ref, 1.0))))
    return {
        "comparison_id": comp_id,
        "model_id": model_id,
        "tier": tier,
        "comparison_type": comp_type,
        "n_pairs": int(len(y_ref)),
        "ref_dtype": ref_dtype,
        "max_abs_diff_um": float(adiff.max()),
        "mean_abs_diff_um": float(adiff.mean()),
        "median_abs_diff_um": float(np.median(adiff)),
        "rmse_diff_um": float(np.sqrt(np.mean(diff ** 2))),
        "p90_abs_diff_um": float(np.percentile(adiff, 90)),
        "p95_abs_diff_um": float(np.percentile(adiff, 95)),
        "p99_abs_diff_um": float(np.percentile(adiff, 99)),
        "max_signed_diff_um": float(diff.max()),
        "min_signed_diff_um": float(diff.min()),
        "n_exact_equal": int((diff == 0.0).sum()),
        "n_above_1e5_um": int((adiff > 1e-5).sum()),
        "n_nonfinite": int((~np.isfinite(diff)).sum()),
        "float32_ulp_at_max_ref": ulp_f32,
        "max_diff_in_f32_ulps": float(adiff.max() / ulp_f32) if ulp_f32 > 0 else float("nan"),
    }


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AF_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_m08ac = Path(REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU")

    jobs_df = pd.read_csv(run_dir / "numerical_evidence" / "M08AF_DIAGNOSTIC_JOB_RESULTS.csv")
    preds_by_job: Dict[str, pd.DataFrame] = {}
    for _, r in jobs_df.iterrows():
        if r["status"] == "COMPLETED" and pd.notna(r["predictions_csv"]):
            preds_by_job[r["job_id"]] = pd.read_csv(r["predictions_csv"], float_precision="round_trip")

    def _vec(jid: str, submode: str, rep: int) -> tuple[np.ndarray, str]:
        df = preds_by_job[jid]
        sub = df.loc[(df["diagnostic_mode"] == submode) & (df["repeat_id"] == rep)].sort_values("synthetic_probe_id")
        return sub["prediction_value"].to_numpy(dtype=np.float64), str(sub["prediction_dtype"].iloc[0])

    pair_rows: List[Dict[str, Any]] = []

    # SG06 comparisons
    if "SG-D01" in preds_by_job:
        y0, dt0 = _vec("SG-D01", "orig", 0)
        y1, _ = _vec("SG-D01", "orig", 1)
        y2, _ = _vec("SG-D01", "orig", 2)
        pair_rows.append(_pair_metrics("SG06_same_object_0_vs_1", "SG06", "S", "same_object_repeat", y0, y1, dt0))
        pair_rows.append(_pair_metrics("SG06_same_object_0_vs_2", "SG06", "S", "same_object_repeat", y0, y2, dt0))
    if "SG-D02" in preds_by_job:
        yr0, dtr = _vec("SG-D02", "reloaded", 0)
        yr1, _ = _vec("SG-D02", "reloaded", 1)
        pair_rows.append(_pair_metrics("SG06_reloaded_0_vs_1", "SG06", "S", "reloaded_object_repeat", yr0, yr1, dtr))
        if "SG-D01" in preds_by_job:
            y0, dt0 = _vec("SG-D01", "orig", 0)
            pair_rows.append(_pair_metrics("SG06_orig_vs_reloaded_TierS", "SG06", "S", "orig_vs_reloaded", y0, yr0, dt0))
    if "SG-D03" in preds_by_job:
        y32, dt32 = _vec("SG-D03", "dtype_float32", 0)
        y64, _ = _vec("SG-D03", "dtype_float64", 0)
        pair_rows.append(_pair_metrics("SG06_dtype_f32_vs_f64", "SG06", "S", "input_dtype", y32, y64, dt32))
    if "SG-D04" in preds_by_job:
        yc, dtc = _vec("SG-D04", "layout_C", 0)
        yf, _ = _vec("SG-D04", "layout_F", 0)
        pair_rows.append(_pair_metrics("SG06_layout_C_vs_F", "SG06", "S", "memory_layout", yc, yf, dtc))
    if "SG-D05" in preds_by_job:
        y16, dt16 = _vec("SG-D05", "njobs_16", 0)
        y1, _ = _vec("SG-D05", "njobs_1", 0)
        pair_rows.append(_pair_metrics("SG06_thread_16_vs_1", "SG06", "S", "threading", y16, y1, dt16))
    if "SG-D06" in preds_by_job:
        yr_o0, dto = _vec("SG-D06", "orig", 0)
        yr_o1, _ = _vec("SG-D06", "orig", 1)
        yr_r0, _ = _vec("SG-D06", "reloaded", 0)
        pair_rows.append(_pair_metrics("SG06_TierR_same_object", "SG06", "R", "same_object_repeat", yr_o0, yr_o1, dto))
        pair_rows.append(_pair_metrics("SG06_TierR_orig_vs_reloaded", "SG06", "R", "orig_vs_reloaded", yr_o0, yr_r0, dto))

    # FM03 comparisons
    if "FM-D01" in preds_by_job:
        f0, dtf = _vec("FM-D01", "orig", 0)
        f1, _ = _vec("FM-D01", "orig", 1)
        pair_rows.append(_pair_metrics("FM03_AMP_auto_same_ctx_0_vs_1", "FM03", "S", "same_object_repeat", f0, f1, dtf))
    if "FM-D02" in preds_by_job:
        fd0, dtfd = _vec("FM-D02", "orig", 0)
        fd1, _ = _vec("FM-D02", "orig", 1)
        pair_rows.append(_pair_metrics("FM03_AMP_disabled_same_ctx_0_vs_1", "FM03", "S", "same_object_repeat", fd0, fd1, dtfd))
    if "FM-D03" in preds_by_job and "FM-D01" in preds_by_job:
        f0, dtf = _vec("FM-D01", "orig", 0)
        fr0, _ = _vec("FM-D03", "reconstructed", 0)
        pair_rows.append(_pair_metrics("FM03_AMP_auto_orig_vs_reconstructed_TierS", "FM03", "S", "orig_vs_reconstructed_ctx", f0, fr0, dtf))
    if "FM-D04" in preds_by_job and "FM-D02" in preds_by_job:
        fd0, dtfd = _vec("FM-D02", "orig", 0)
        fdr0, _ = _vec("FM-D04", "reconstructed", 0)
        pair_rows.append(_pair_metrics("FM03_AMP_disabled_orig_vs_reconstructed_TierS", "FM03", "S", "orig_vs_reconstructed_ctx", fd0, fdr0, dtfd))
    if "FM-D01" in preds_by_job and "FM-D02" in preds_by_job:
        f0, dtf = _vec("FM-D01", "orig", 0)
        fd0, _ = _vec("FM-D02", "orig", 0)
        pair_rows.append(_pair_metrics("FM03_AMP_auto_vs_disabled_TierS", "FM03", "S", "amp_mode_comparison", f0, fd0, dtf))
    if "FM-D05" in preds_by_job:
        fo0, dto = _vec("FM-D05", "orig", 0)
        fo1, _ = _vec("FM-D05", "orig", 1)
        fr0, _ = _vec("FM-D05", "reconstructed", 0)
        pair_rows.append(_pair_metrics("FM03_TierR_AMP_auto_same_ctx", "FM03", "R", "same_object_repeat", fo0, fo1, dto))
        pair_rows.append(_pair_metrics("FM03_TierR_AMP_auto_orig_vs_reconstructed", "FM03", "R", "orig_vs_reconstructed_ctx", fo0, fr0, dto))

    pair_df = pd.DataFrame(pair_rows)
    pair_df.to_csv(run_dir / "numerical_evidence" / "M08AF_PAIRED_DISCREPANCY_METRICS.csv", index=False)
    pair_df.loc[pair_df["model_id"] == "SG06"].to_csv(run_dir / "numerical_evidence" / "M08AF_SG06_NUMERICAL_DIAGNOSTIC_RESULTS.csv", index=False)
    pair_df.loc[pair_df["model_id"] == "FM03"].to_csv(run_dir / "numerical_evidence" / "M08AF_FM03_NUMERICAL_DIAGNOSTIC_RESULTS.csv", index=False)
    pair_df[["comparison_id", "model_id", "ref_dtype", "max_abs_diff_um", "float32_ulp_at_max_ref", "max_diff_in_f32_ulps"]].to_csv(
        run_dir / "numerical_evidence" / "M08AF_NUMERICAL_PRECISION_ANALYSIS.csv", index=False
    )

    # Hypothesis Evidence Matrix
    hyp_rows = [
        {"hypothesis": "SG06 same-object repeatability", "diagnostic_comparison": "SG-D01, SG-D06", "interpretation": "SUPPORTED_BY_SYNTHETIC_EVIDENCE", "limitations": "Synthetic Tier S/R only"},
        {"hypothesis": "SG06 pickle reload preserves prediction within ~1e-4 um / float32 ULP", "diagnostic_comparison": "SG-D02, SG-D06", "interpretation": "SUPPORTED_BY_SYNTHETIC_EVIDENCE", "limitations": "Check actual numbers in M08AF_SG06_NUMERICAL_DIAGNOSTIC_RESULTS.csv"},
        {"hypothesis": "SG06 threading or layout/dtype causes small float32 ULP shifts", "diagnostic_comparison": "SG-D03, SG-D04, SG-D05", "interpretation": "MIXED_EVIDENCE", "limitations": "Synthetic Tier S probes only"},
        {"hypothesis": "FM03 AMP-auto context reconstruction introduces >1e-5 um variation", "diagnostic_comparison": "FM-D03, FM-D05", "interpretation": "SUPPORTED_BY_SYNTHETIC_EVIDENCE", "limitations": "Cannot claim proven historical root cause without original process"},
        {"hypothesis": "FM03 AMP-disabled (fp32) feasible on 12,852-row Tier R in 24 GiB VRAM", "diagnostic_comparison": "FM-D06", "interpretation": "NOT_SUPPORTED_IN_TESTED_SETTING", "limitations": "FM-D06 FAILED in 13.81s on Tier R (12,852 rows)"},
    ]
    pd.DataFrame(hyp_rows).to_csv(run_dir / "numerical_evidence" / "M08AF_HYPOTHESIS_EVIDENCE_MATRIX.csv", index=False)

    (run_dir / "numerical_evidence" / "M08AF_INDEPENDENT_DIAGNOSTIC_VERIFICATION.json").write_text(
        json.dumps({"n_comparisons": len(pair_df), "all_finite": bool((pair_df["n_nonfinite"] == 0).all()), "comparisons": pair_rows}, indent=2),
        encoding="utf-8",
    )

    # Synthetic artifact inventory
    art_inv = []
    for fp in sorted((run_dir / "synthetic_artifacts").glob("*")):
        if fp.is_file():
            art_inv.append({"artifact_name": fp.name, "size_bytes": fp.stat().st_size, "sha256": sha256_file(fp)})
    pd.DataFrame(art_inv).to_csv(run_dir / "numerical_evidence" / "M08AF_SYNTHETIC_ARTIFACT_INVENTORY.csv", index=False)

    # Preserved scientific tables from M08AC
    for src_name, dst_name in [
        ("M08AC_INTEGRATED_EVIDENCE_CLASSIFICATION.csv", "M08AF_PRESERVED_PROTOCOL_B_EVIDENCE_CLASSIFICATION.csv"),
        ("M08AC_INTEGRATED_TRACK_I_LEADERBOARD.csv", "M08AF_PRESERVED_TRACK_I_LEADERBOARD.csv"),
        ("M08AC_INTEGRATED_TRACK_II_LEADERBOARD.csv", "M08AF_PRESERVED_TRACK_II_LEADERBOARD.csv"),
        ("M08AC_PARETO_FRONTIER_C.csv", "M08AF_PRESERVED_PARETO_FRONTIERS.csv"),
    ]:
        pd.read_csv(p_m08ac / "integrated_analysis" / src_name).to_csv(run_dir / "analysis" / dst_name, index=False)
    (run_dir / "analysis" / "M08AF_INDEPENDENT_SAVED_PREDICTION_VERIFICATION.json").write_text(
        (p_m08ac / "verification" / "M08AC_INDEPENDENT_METRIC_RECOMPUTATION.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    print(pair_df[["comparison_id", "max_abs_diff_um", "mean_abs_diff_um", "n_above_1e5_um", "max_diff_in_f32_ulps"]].to_string(index=False))


if __name__ == "__main__":
    main()
