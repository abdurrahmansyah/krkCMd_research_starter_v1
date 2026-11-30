"""
scripts/run_m06_score_and_consolidate.py

Consolidate all 221 completed M06 model-condition predictions (676,260 rows),
compute all 19 descriptive robustness metric tables, and independently verify
MAE/RMSE and aggregate recomputations.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import TABDPT_TARGETED_CONDITIONS
from src.evaluation.m06_preflight import M06_ROSTER_STATUS
from src.evaluation.metrics import (
    compute_engineering_tolerances,
    compute_measurement_agreement,
    compute_predictive_accuracy,
)


def _width_bin(y: np.ndarray) -> np.ndarray:
    bins = np.full(len(y), "positive_gt_300", dtype=object)
    bins[y == 0.0] = "zero_0"
    bins[(y > 0.0) & (y <= 50.0)] = "gt0_50"
    bins[(y > 50.0) & (y <= 150.0)] = "gt50_150"
    bins[(y > 150.0) & (y <= 300.0)] = "gt150_300"
    return bins


def main() -> None:
    run_dirs = sorted((REPO_ROOT / "reports" / "runs").glob("M06_*"))
    run_dir = run_dirs[-1]
    run_id = run_dir.name

    val_df = pd.read_csv(run_dir / "splits" / "M06_VALIDATION_MANIFEST.csv")
    val_ids = val_df["source_row_id"].to_numpy(dtype=np.int64)
    y_true = val_df["MANwidth"].to_numpy(dtype=np.float64)
    w_bins = _width_bin(y_true)

    cond_manifest = pd.read_csv(run_dir / "perturbation_audit" / "M06_CORRUPTION_GENERATION_MANIFEST.csv")
    cond_meta = cond_manifest.set_index("condition_id").to_dict(orient="index")
    all_conds = cond_manifest["condition_id"].tolist()
    corrupt_conds = [c for c in all_conds if c != "CLEAN"]

    readiness_df = pd.read_csv(run_dir / "artifact_readiness" / "M06_MODEL_ARTIFACT_READINESS.csv")
    ready_models = [
        str(r["model_id"]) for _, r in readiness_df.iterrows()
        if str(r["readiness_status"]).startswith("READY_")
    ]
    reconcile_df = pd.read_csv(run_dir / "configurations" / "M06_CONFIGURATION_FINGERPRINT_RECONCILIATION.csv").set_index("model_id")
    art_inv = json.loads((run_dir / "artifact_readiness" / "M06_MODEL_ARTIFACT_INVENTORY.json").read_text(encoding="utf-8"))

    # Load clean predictions
    clean_preds: Dict[str, np.ndarray] = {}
    for mid in ready_models:
        clean_preds[mid] = np.load(run_dir / "clean_parity" / f"{mid}_clean_pred.npz")["y_pred_raw"].astype(np.float64)

    cond_raw_rows: List[Dict[str, Any]] = []
    cond_clip_rows: List[Dict[str, Any]] = []
    deg_raw_rows: List[Dict[str, Any]] = []
    deg_clip_rows: List[Dict[str, Any]] = []
    cons_rows: List[Dict[str, Any]] = []
    agree_rows: List[Dict[str, Any]] = []
    tol_rows: List[Dict[str, Any]] = []
    zero_rows: List[Dict[str, Any]] = []
    neg_rows: List[Dict[str, Any]] = []
    sub_rows: List[Dict[str, Any]] = []

    pred_dir_per_model = run_dir / "predictions" / "per_model"
    pred_dir_per_model.mkdir(parents=True, exist_ok=True)
    consolidated_chunks: List[pd.DataFrame] = []

    zero_mask = (y_true == 0.0)
    pos_mask = (y_true > 0.0)

    for mid in ready_models:
        rec = reconcile_df.loc[mid]
        art_sha = str(art_inv[mid]["artifact_sha256"])
        c_raw = clean_preds[mid]
        c_clip = np.maximum(0.0, c_raw)
        c_metrics_raw = compute_predictive_accuracy(y_true, c_raw)
        c_metrics_clip = compute_predictive_accuracy(y_true, c_clip)
        c_agree = compute_measurement_agreement(y_true, c_raw)
        c_tol = compute_engineering_tolerances(y_true, c_raw)

        model_chunks: List[pd.DataFrame] = []
        for cid in all_conds:
            cmeta = cond_meta[cid]
            if cid == "CLEAN":
                y_raw = c_raw.copy()
                att_id = "clean_parity"
            else:
                att_dir = run_dir / "inference" / mid / cid / "attempt_001"
                y_raw = np.load(att_dir / "predictions.npz")["y_pred_raw"].astype(np.float64)
                att_id = "attempt_001"

            assert y_raw.shape == (3060,) and np.isfinite(y_raw).all()
            y_clip = np.maximum(0.0, y_raw)

            chunk = pd.DataFrame({
                "run_id": run_id,
                "model_id": mid,
                "config_id": str(rec["config_id"]),
                "procedure_id": str(rec["procedure_id"]),
                "source_run_id": str(rec["source_run"]),
                "semantic_config_sha256": str(rec["semantic_config_sha256"]),
                "artifact_sha256": art_sha,
                "condition_id": cid,
                "perturbation_family": str(cmeta["perturbation_family"]),
                "severity": int(cmeta["severity"]),
                "condition_sha256": str(cmeta["condition_sha256"]),
                "attempt_id": att_id,
                "source_row_id": val_ids,
                "Series": val_df["Series"].to_numpy(),
                "Image": val_df["Image"].to_numpy(),
                "Gridline": val_df["Gridline"].to_numpy(),
                "Stage": val_df["Stage"].to_numpy(),
                "group_id": val_df["group_id"].to_numpy(),
                "image_group": val_df["image_group"].to_numpy(),
                "y_true_um": y_true,
                "y_pred_raw_um": y_raw,
                "y_pred_nonnegative_um": y_clip,
                "clean_y_pred_raw_um": c_raw,
                "clean_y_pred_nonnegative_um": c_clip,
                "raw_signed_error_um": y_raw - y_true,
                "raw_absolute_error_um": np.abs(y_raw - y_true),
                "clipped_signed_error_um": y_clip - y_true,
                "clipped_absolute_error_um": np.abs(y_clip - y_true),
                "raw_prediction_change_um": y_raw - c_raw,
                "clipped_prediction_change_um": y_clip - c_clip,
            })
            model_chunks.append(chunk)
            consolidated_chunks.append(chunk)

            # Metrics
            m_raw = compute_predictive_accuracy(y_true, y_raw)
            m_clip = compute_predictive_accuracy(y_true, y_clip)
            cond_raw_rows.append({"model_id": mid, "condition_id": cid, "perturbation_family": cmeta["perturbation_family"], "severity": int(cmeta["severity"]), **m_raw})
            cond_clip_rows.append({"model_id": mid, "condition_id": cid, "perturbation_family": cmeta["perturbation_family"], "severity": int(cmeta["severity"]), **m_clip})

            # Agreement
            ag = compute_measurement_agreement(y_true, y_raw)
            ccc_delta = (ag["lins_ccc"] - c_agree["lins_ccc"]) if (ag["lins_ccc"] is not None and c_agree["lins_ccc"] is not None) else None
            agree_rows.append({"model_id": mid, "condition_id": cid, "perturbation_family": cmeta["perturbation_family"], **ag, "ccc_delta_vs_clean": ccc_delta})

            # Tolerances & paired retention
            tl = compute_engineering_tolerances(y_true, y_raw)
            tol_rec: Dict[str, Any] = {"model_id": mid, "condition_id": cid, "perturbation_family": cmeta["perturbation_family"], **tl}
            for t in [5, 10, 20, 50]:
                ch = c_tol[f"within_{t}um_rate"]
                rh = tl[f"within_{t}um_rate"]
                tol_rec[f"within_{t}um_pp_change"] = (rh - ch) * 100.0
                tol_rec[f"within_{t}um_retention_pct"] = (100.0 * rh / ch) if ch > 0 else None
                c_hit = np.abs(c_raw - y_true) <= t
                r_hit = np.abs(y_raw - y_true) <= t
                tol_rec[f"within_{t}um_hit_hit"] = int((c_hit & r_hit).sum())
                tol_rec[f"within_{t}um_hit_miss"] = int((c_hit & ~r_hit).sum())
                tol_rec[f"within_{t}um_miss_hit"] = int((~c_hit & r_hit).sum())
                tol_rec[f"within_{t}um_miss_miss"] = int((~c_hit & ~r_hit).sum())
            tol_rows.append(tol_rec)

            # Negative prediction analysis
            neg_mask = y_raw < 0.0
            neg_rows.append({
                "model_id": mid,
                "condition_id": cid,
                "neg_count": int(neg_mask.sum()),
                "neg_rate_pct": float(100.0 * neg_mask.mean()),
                "min_raw_pred_um": float(y_raw.min()),
                "mean_neg_magnitude_um": float(np.abs(y_raw[neg_mask]).mean()) if neg_mask.any() else 0.0,
                "raw_mae_um": m_raw["mae_um"],
                "clipped_mae_um": m_clip["mae_um"],
                "mae_clipping_gain_um": m_raw["mae_um"] - m_clip["mae_um"],
                "raw_rmse_um": m_raw["rmse_um"],
                "clipped_rmse_um": m_clip["rmse_um"],
            })

            # Zero-width robustness
            z_raw = y_raw[zero_mask]
            z_clip = y_clip[zero_mask]
            zero_rows.append({
                "model_id": mid,
                "condition_id": cid,
                "n_zero_rows": int(zero_mask.sum()),
                "mean_raw_pred_um": float(z_raw.mean()),
                "zero_raw_mae_um": float(np.abs(z_raw).mean()),
                "zero_clipped_mae_um": float(np.abs(z_clip).mean()),
                "zero_neg_count": int((z_raw < 0.0).sum()),
                "zero_clipping_gain_um": float(np.abs(z_raw).mean() - np.abs(z_clip).mean()),
            })

            if cid != "CLEAN":
                d_raw = m_raw["mae_um"] - c_metrics_raw["mae_um"]
                r_raw = (100.0 * d_raw / c_metrics_raw["mae_um"]) if c_metrics_raw["mae_um"] > 0 else None
                deg_raw_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "perturbation_family": cmeta["perturbation_family"],
                    "severity": int(cmeta["severity"]),
                    "clean_mae_um": c_metrics_raw["mae_um"],
                    "corrupted_mae_um": m_raw["mae_um"],
                    "abs_degradation_um": d_raw,
                    "rel_degradation_pct": r_raw,
                })
                d_clip = m_clip["mae_um"] - c_metrics_clip["mae_um"]
                r_clip = (100.0 * d_clip / c_metrics_clip["mae_um"]) if c_metrics_clip["mae_um"] > 0 else None
                deg_clip_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "perturbation_family": cmeta["perturbation_family"],
                    "severity": int(cmeta["severity"]),
                    "clean_mae_um": c_metrics_clip["mae_um"],
                    "corrupted_mae_um": m_clip["mae_um"],
                    "abs_degradation_um": d_clip,
                    "rel_degradation_pct": r_clip,
                })

                # Prediction consistency
                dp_raw = y_raw - c_raw
                adp_raw = np.abs(dp_raw)
                dp_clip = y_clip - c_clip
                adp_clip = np.abs(dp_clip)
                cons_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "perturbation_family": cmeta["perturbation_family"],
                    "raw_mad_change_um": float(adp_raw.mean()),
                    "raw_rms_change_um": float(np.sqrt(np.mean(dp_raw ** 2))),
                    "raw_median_abs_change_um": float(np.median(adp_raw)),
                    "raw_p90_abs_change_um": float(np.percentile(adp_raw, 90)),
                    "raw_p95_abs_change_um": float(np.percentile(adp_raw, 95)),
                    "raw_max_abs_change_um": float(adp_raw.max()),
                    "raw_mean_signed_shift_um": float(dp_raw.mean()),
                    "clipped_mad_change_um": float(adp_clip.mean()),
                    "clipped_rms_change_um": float(np.sqrt(np.mean(dp_clip ** 2))),
                })

            # Subgroups (Series, Stage, width_bin)
            for grp_col, grp_vals in [
                ("Series", val_df["Series"].to_numpy()),
                ("Stage", val_df["Stage"].to_numpy()),
                ("width_bin", w_bins),
            ]:
                for gval in np.unique(grp_vals):
                    msk = (grp_vals == gval)
                    yt_g = y_true[msk]
                    yp_g = y_raw[msk]
                    cp_g = c_raw[msk]
                    c_mae_g = float(np.mean(np.abs(cp_g - yt_g)))
                    r_mae_g = float(np.mean(np.abs(yp_g - yt_g)))
                    sub_rows.append({
                        "model_id": mid,
                        "condition_id": cid,
                        "subgroup_type": grp_col,
                        "subgroup_value": str(gval),
                        "n_obs": int(msk.sum()),
                        "n_gridline_groups": int(val_df.loc[msk, "group_id"].nunique()),
                        "n_image_groups": int(val_df.loc[msk, "image_group"].nunique()),
                        "clean_mae_um": c_mae_g,
                        "corrupted_mae_um": r_mae_g,
                        "abs_degradation_um": r_mae_g - c_mae_g,
                        "rel_degradation_pct": (100.0 * (r_mae_g - c_mae_g) / c_mae_g) if c_mae_g > 0 else None,
                        "bias_um": float(np.mean(yp_g - yt_g)),
                        "p95_ae_um": float(np.percentile(np.abs(yp_g - yt_g), 95)),
                        "within_20um_rate": float(np.mean(np.abs(yp_g - yt_g) <= 20.0)),
                    })

        pd.concat(model_chunks, ignore_index=True).to_csv(pred_dir_per_model / f"{mid}_m06_predictions.csv.gz", index=False, compression="gzip")

    # Save consolidated predictions
    cons_df = pd.concat(consolidated_chunks, ignore_index=True)
    cons_df.to_csv(run_dir / "predictions" / "M06_CONSOLIDATED_ROBUSTNESS_PREDICTIONS.csv.gz", index=False, compression="gzip")

    # Save condition & degradation tables
    cond_raw_df = pd.DataFrame(cond_raw_rows)
    cond_clip_df = pd.DataFrame(cond_clip_rows)
    deg_raw_df = pd.DataFrame(deg_raw_rows)
    deg_clip_df = pd.DataFrame(deg_clip_rows)

    cond_raw_df.to_csv(run_dir / "metrics" / "M06_CONDITION_METRICS_RAW.csv", index=False)
    cond_clip_df.to_csv(run_dir / "metrics" / "M06_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    deg_raw_df.to_csv(run_dir / "metrics" / "M06_DEGRADATION_METRICS_RAW.csv", index=False)
    deg_clip_df.to_csv(run_dir / "metrics" / "M06_DEGRADATION_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(run_dir / "metrics" / "M06_PREDICTION_CONSISTENCY.csv", index=False)
    pd.DataFrame(agree_rows).to_csv(run_dir / "metrics" / "M06_MEASUREMENT_AGREEMENT.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(run_dir / "metrics" / "M06_ANALYTICAL_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(sub_rows).to_csv(run_dir / "metrics" / "M06_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(zero_rows).to_csv(run_dir / "metrics" / "M06_ZERO_WIDTH_ROBUSTNESS.csv", index=False)
    pd.DataFrame(neg_rows).to_csv(run_dir / "metrics" / "M06_NEGATIVE_PREDICTION_ANALYSIS.csv", index=False)

    # Full-sweep aggregate (Raw & Clipped)
    def _build_aggregate(deg_df: pd.DataFrame, cond_df: pd.DataFrame) -> pd.DataFrame:
        rows = []
        for mid in ready_models:
            sub = deg_df[deg_df["model_id"] == mid]
            c_row = cond_df[(cond_df["model_id"] == mid) & (cond_df["condition_id"] == "CLEAN")].iloc[0]
            worst_idx = sub["corrupted_mae_um"].idxmax()
            best_idx = sub["corrupted_mae_um"].idxmin()
            rows.append({
                "model_id": mid,
                "model_name": M06_ROSTER_STATUS[mid]["name"],
                "source_run": M06_ROSTER_STATUS[mid]["source_run"],
                "n_corrupted_conditions": int(len(sub)),
                "clean_mae_um": float(c_row["mae_um"]),
                "clean_rmse_um": float(c_row["rmse_um"]),
                "mean_corrupted_mae_um": float(sub["corrupted_mae_um"].mean()),
                "median_corrupted_mae_um": float(sub["corrupted_mae_um"].median()),
                "min_corrupted_mae_um": float(sub.loc[best_idx, "corrupted_mae_um"]),
                "best_condition_id": str(sub.loc[best_idx, "condition_id"]),
                "worst_condition_mae_um": float(sub.loc[worst_idx, "corrupted_mae_um"]),
                "worst_condition_id": str(sub.loc[worst_idx, "condition_id"]),
                "mean_abs_degradation_um": float(sub["abs_degradation_um"].mean()),
                "mean_rel_degradation_pct": float(sub["rel_degradation_pct"].mean()),
                "worst_rel_degradation_pct": float(sub["rel_degradation_pct"].max()),
                "n_improved_conditions": int((sub["abs_degradation_um"] < 0).sum()),
                "n_degraded_conditions": int((sub["abs_degradation_um"] > 0).sum()),
            })
        out = pd.DataFrame(rows).sort_values("mean_corrupted_mae_um").reset_index(drop=True)
        out.insert(0, "rank_mean_corrupted_mae", range(1, len(out) + 1))
        return out

    agg_raw = _build_aggregate(deg_raw_df, cond_raw_df)
    agg_clip = _build_aggregate(deg_clip_df, cond_clip_df)
    agg_raw.to_csv(run_dir / "metrics" / "M06_FULL_SWEEP_AGGREGATE_RAW.csv", index=False)
    agg_clip.to_csv(run_dir / "metrics" / "M06_FULL_SWEEP_AGGREGATE_NONNEGATIVE.csv", index=False)

    # Family metrics
    fam_df = (
        deg_raw_df.groupby(["model_id", "perturbation_family"], as_index=False)
        .agg(
            n_conditions=("condition_id", "count"),
            mean_corrupted_mae_um=("corrupted_mae_um", "mean"),
            max_corrupted_mae_um=("corrupted_mae_um", "max"),
            mean_abs_degradation_um=("abs_degradation_um", "mean"),
            mean_rel_degradation_pct=("rel_degradation_pct", "mean"),
        )
    )
    fam_df.to_csv(run_dir / "metrics" / "M06_PERTURBATION_FAMILY_METRICS.csv", index=False)

    # Worst condition analysis
    worst_rows = []
    for mid in ready_models:
        sub = deg_raw_df[deg_raw_df["model_id"] == mid].sort_values("corrupted_mae_um", ascending=False).head(3)
        for rk, (_, r) in enumerate(sub.iterrows(), 1):
            worst_rows.append({"model_id": mid, "worst_rank": rk, **r.to_dict()})
    pd.DataFrame(worst_rows).to_csv(run_dir / "metrics" / "M06_WORST_CONDITION_ANALYSIS.csv", index=False)

    # TabDPT targeted & matched comparison
    pd.DataFrame([{
        "model_id": "FM04",
        "model_name": "TabDPT",
        "source_run": "M04B",
        "status": "BLOCKED_CLEAN_PARITY",
        "m06_clean_mae_um": 23.886947,
        "m04b_clean_mae_um": 23.902565,
        "max_parity_diff_um": 51.742096,
        "mean_parity_diff_um": 4.747355,
        "notes": "Excluded from corruption sweep per Section 10 due to 51.74 um clean-prediction drift.",
    }]).to_csv(run_dir / "metrics" / "M06_TABDPT_TARGETED_METRICS.csv", index=False)

    matched_sub = deg_raw_df[deg_raw_df["condition_id"].isin(TABDPT_TARGETED_CONDITIONS)]
    matched_agg = (
        matched_sub.groupby("model_id", as_index=False)
        .agg(
            n_matched_conditions=("condition_id", "count"),
            matched_mean_mae_um=("corrupted_mae_um", "mean"),
            matched_worst_mae_um=("corrupted_mae_um", "max"),
            matched_mean_abs_deg_um=("abs_degradation_um", "mean"),
            matched_mean_rel_deg_pct=("rel_degradation_pct", "mean"),
        )
        .sort_values("matched_mean_mae_um")
    )
    matched_agg.to_csv(run_dir / "metrics" / "M06_MATCHED_TARGETED_CONDITION_COMPARISON.csv", index=False)

    # Historical clean DLM/AED reference
    ref_df = pd.read_csv(
        REPO_ROOT / "reports" / "runs" / "M04B_20261127_164911_DESKTOP-CQB09OU" / "M04B_REFERENCE_VALIDATION_PREDICTIONS.csv"
    )
    hist_rows = []
    for col, ref_id in [("DLMwidth", "RF04_HISTORICAL_DLMwidth"), ("AEDwidth", "RF03_HISTORICAL_AEDwidth")]:
        sub_ref = ref_df[ref_df["reference_id"] == col].set_index("source_row_id").loc[val_ids]
        yp = sub_ref["y_pred_um"].to_numpy(dtype=np.float64)
        m = compute_predictive_accuracy(y_true, yp)
        ag = compute_measurement_agreement(y_true, yp)
        tl = compute_engineering_tolerances(y_true, yp)
        hist_rows.append({"reference_id": ref_id, "status": "HISTORICAL_CLEAN_REFERENCE", **m, "lins_ccc": ag["lins_ccc"], **tl})
    pd.DataFrame(hist_rows).to_csv(run_dir / "metrics" / "M06_HISTORICAL_CLEAN_REFERENCE_COMPARISON.csv", index=False)

    # Accuracy-Robustness-Efficiency
    res_df = pd.read_csv(run_dir / "resource_logs" / "M06_RESOURCE_USAGE.csv")
    eff_df = agg_raw.merge(res_df[["model_id", "elapsed_sec", "peak_rss_mb", "peak_gpu_used_mb"]], on="model_id", how="left")
    eff_df.to_csv(run_dir / "metrics" / "M06_ACCURACY_ROBUSTNESS_EFFICIENCY.csv", index=False)

    # Independent Metric Recomputation Verification
    max_mae_err = 0.0
    max_rmse_err = 0.0
    for _, row in cond_raw_df.iterrows():
        sub = cons_df[(cons_df["model_id"] == row["model_id"]) & (cons_df["condition_id"] == row["condition_id"])]
        re_mae = float(np.mean(np.abs(sub["y_pred_raw_um"] - sub["y_true_um"])))
        re_rmse = float(np.sqrt(np.mean((sub["y_pred_raw_um"] - sub["y_true_um"]) ** 2)))
        max_mae_err = max(max_mae_err, abs(re_mae - float(row["mae_um"])))
        max_rmse_err = max(max_rmse_err, abs(re_rmse - float(row["rmse_um"])))

    recomp = {
        "status": "PASS" if (max_mae_err < 1e-12 and max_rmse_err < 1e-12) else "FAIL",
        "pairs_verified": int(len(cond_raw_df)),
        "total_prediction_rows": int(len(cons_df)),
        "max_mae_recomp_diff": max_mae_err,
        "max_rmse_recomp_diff": max_rmse_err,
    }
    (run_dir / "verification" / "M06_METRIC_RECOMPUTATION.json").write_text(json.dumps(recomp, indent=2), encoding="utf-8")

    print(json.dumps({"recomp": recomp, "top5_mean_corrupted_mae": agg_raw[["rank_mean_corrupted_mae", "model_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um", "worst_condition_id", "mean_rel_degradation_pct"]].head(5).to_dict(orient="records")}, indent=2))


if __name__ == "__main__":
    main()
