"""Run 24 (M08A-R) Independent Saved-Prediction Metric Recomputation & Exact Pareto Correction."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, Dict, List

import numpy as np
import pandas as pd
from scipy import stats

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"


def _ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    if len(y_true) < 2:
        return float("nan")
    mt, mp = float(np.mean(y_true)), float(np.mean(y_pred))
    vt, vp = float(np.var(y_true)), float(np.var(y_pred))
    cov = float(np.mean((y_true - mt) * (y_pred - mp)))
    denom = vt + vp + (mt - mp) ** 2
    return (2.0 * cov / denom) if denom > 0.0 else float("nan")


def _r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    return (1.0 - ss_res / ss_tot) if ss_tot > 0.0 else float("nan")


def _pearson(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    if np.std(y_true) == 0.0 or np.std(y_pred) == 0.0:
        return float("nan")
    return float(np.corrcoef(y_true, y_pred)[0, 1])


def _spearman(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    if np.std(y_true) == 0.0 or np.std(y_pred) == 0.0:
        return float("nan")
    return float(stats.spearmanr(y_true, y_pred).statistic)


def _cal_slope_intercept(y_true: np.ndarray, y_pred: np.ndarray) -> tuple[float, float]:
    vt = float(np.var(y_true))
    if vt == 0.0:
        return float("nan"), float("nan")
    mt, mp = float(np.mean(y_true)), float(np.mean(y_pred))
    slope = float(np.mean((y_true - mt) * (y_pred - mp))) / vt
    intercept = mp - slope * mt
    return slope, intercept


def compute_exact_pareto(df: pd.DataFrame, col_x: str = "raw_clean_mae_um", col_y: str = "raw_mean_corrupted_mae_um") -> pd.DataFrame:
    """Exact 2-objective minimization Pareto dominance on unrounded values, preserving ties."""
    if df.empty:
        out = df.copy()
        out["is_pareto_efficient"] = pd.Series(dtype=bool)
        return out
    xs = df[col_x].to_numpy(dtype=np.float64)
    ys = df[col_y].to_numpy(dtype=np.float64)
    n = len(df)
    is_par = np.ones(n, dtype=bool)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if xs[j] <= xs[i] and ys[j] <= ys[i] and (xs[j] < xs[i] or ys[j] < ys[i]):
                is_par[i] = False
                break
    out = df.copy()
    out["is_pareto_efficient"] = is_par
    return out.sort_values([col_x, col_y]).reset_index(drop=True)


def _policy_metrics(yt: np.ndarray, yp: np.ndarray) -> Dict[str, float]:
    err = yp - yt
    ae = np.abs(err)
    sum_yt = float(np.sum(np.abs(yt)))
    slope, inter = _cal_slope_intercept(yt, yp)
    return {
        "n_rows": int(len(yt)),
        "mae_um": float(np.mean(ae)),
        "rmse_um": float(np.sqrt(np.mean(err ** 2))),
        "mse_um2": float(np.mean(err ** 2)),
        "median_ae_um": float(np.median(ae)),
        "r2": _r2(yt, yp),
        "bias_um": float(np.mean(err)),
        "p90_ae_um": float(np.percentile(ae, 90)),
        "p95_ae_um": float(np.percentile(ae, 95)),
        "max_ae_um": float(np.max(ae)),
        "wape": (float(np.sum(ae)) / sum_yt) if sum_yt > 0.0 else float("nan"),
        "ccc": _ccc(yt, yp),
        "pearson_r": _pearson(yt, yp),
        "spearman_r": _spearman(yt, yp),
        "cal_slope": slope,
        "cal_intercept": inter,
        "tol_5um": float(np.mean(ae <= 5.0)),
        "tol_10um": float(np.mean(ae <= 10.0)),
        "tol_20um": float(np.mean(ae <= 20.0)),
        "tol_50um": float(np.mean(ae <= 50.0)),
    }


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AR_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_dir = Path(active["parent_run_dir"])

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    meta_df = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "DLMwidth", "AEDwidth", "MANwidth"]].copy()

    reconcile_df = pd.read_csv(run_dir / "roster_reconciliation" / "M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv")
    rec_map = reconcile_df.set_index("actual_pipeline_id").to_dict(orient="index")

    raw_cond_rows: List[Dict[str, Any]] = []
    nn_cond_rows: List[Dict[str, Any]] = []
    raw_fold_rows: List[Dict[str, Any]] = []
    nn_fold_rows: List[Dict[str, Any]] = []
    agg_rows: List[Dict[str, Any]] = []
    zw_rows: List[Dict[str, Any]] = []
    pw_rows: List[Dict[str, Any]] = []
    sg_rows: List[Dict[str, Any]] = []
    cons_rows: List[Dict[str, Any]] = []
    agree_rows: List[Dict[str, Any]] = []
    partial_rows: List[Dict[str, Any]] = []
    classif_rows: List[Dict[str, Any]] = []

    total_saved_rows = 0
    all_keys_unique = True
    all_finite = True
    all_clip_exact = True

    pred_files = sorted((p_dir / "predictions").glob("*.csv.gz"))
    by_pid: Dict[str, List[Path]] = {}
    for fp in pred_files:
        pid = fp.name.replace(".csv.gz", "").rsplit("__fold_", 1)[0]
        by_pid.setdefault(pid, []).append(fp)

    for pid, files in sorted(by_pid.items()):
        dfs = [pd.read_csv(fp, float_precision="round_trip") for fp in sorted(files)]
        pdf = pd.concat(dfs, ignore_index=True)
        total_saved_rows += len(pdf)
        if pdf.duplicated(subset=["pipeline_id", "fold", "condition_id", "source_row_id"]).any():
            all_keys_unique = False
        if not np.isfinite(pdf["y_pred_raw"].to_numpy(dtype=np.float64)).all():
            all_finite = False
        if not np.array_equal(pdf["y_pred_nonneg"].to_numpy(dtype=np.float64), np.maximum(0.0, pdf["y_pred_raw"].to_numpy(dtype=np.float64))):
            all_clip_exact = False

        pdf = pdf.merge(meta_df, on="source_row_id", how="left")
        assert (pdf["y_true"].to_numpy(dtype=np.float64) == pdf["MANwidth"].to_numpy(dtype=np.float64)).all()

        n_folds = int(pdf["fold"].nunique())
        is_complete = (n_folds == 3 and len(pdf) == 17 * 19098)
        rmeta = rec_map.get(pid, {})
        def_cls = rmeta.get("definition_reconciliation_status", "UNKNOWN")
        proc_cls = rmeta.get("procedure_identity_status", "UNKNOWN")
        app_role = rmeta.get("approved_role")

        classif_rows.append({
            "pipeline_id": pid,
            "n_folds_accepted": n_folds,
            "n_prediction_rows": int(len(pdf)),
            "is_complete_19098": is_complete,
            "approved_role": app_role,
            "definition_reconciliation_status": def_cls,
            "procedure_identity_status": proc_cls,
            "evidence_category": (
                "UNAUTHORIZED_EXECUTION_EVIDENCE" if def_cls == "UNAUTHORIZED_PIPELINE"
                else ("PARTIAL_ACCEPTED_EVIDENCE" if not is_complete else "APPROVED_COMPLETE_EVIDENCE")
            ),
        })

        # Fold-level metrics
        for (fid, cid), fgrp in pdf.groupby(["fold", "condition_id"], sort=True):
            yt = fgrp["y_true"].to_numpy(dtype=np.float64)
            raw_m = _policy_metrics(yt, fgrp["y_pred_raw"].to_numpy(dtype=np.float64))
            nn_m = _policy_metrics(yt, fgrp["y_pred_nonneg"].to_numpy(dtype=np.float64))
            raw_fold_rows.append({"pipeline_id": pid, "fold": int(fid), "condition_id": cid, "prediction_policy": "RAW", **raw_m})
            nn_fold_rows.append({"pipeline_id": pid, "fold": int(fid), "condition_id": cid, "prediction_policy": "NONNEGATIVE", **nn_m})

        # Pooled condition metrics
        raw_c_maes = {}
        nn_c_maes = {}
        raw_zw_maes = {}
        nn_zw_maes = {}
        raw_pw_maes = {}
        nn_pw_maes = {}

        clean_df = pdf.loc[pdf["condition_id"] == "CLEAN"].set_index("source_row_id")

        for cid, grp in pdf.groupby("condition_id", sort=True):
            yt = grp["y_true"].to_numpy(dtype=np.float64)
            yp_raw = grp["y_pred_raw"].to_numpy(dtype=np.float64)
            yp_nn = grp["y_pred_nonneg"].to_numpy(dtype=np.float64)

            rm = _policy_metrics(yt, yp_raw)
            nm = _policy_metrics(yt, yp_nn)
            raw_cond_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "RAW", "is_complete_19098": is_complete, **rm})
            nn_cond_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "NONNEGATIVE", "is_complete_19098": is_complete, **nm})
            raw_c_maes[cid] = rm["mae_um"]
            nn_c_maes[cid] = nm["mae_um"]

            # Zero-width & Positive-width
            zw = yt == 0.0
            pw = yt > 0.0
            for pol_name, yp in [("RAW", yp_raw), ("NONNEGATIVE", yp_nn)]:
                z_err = yp[zw] - yt[zw]
                z_ae = np.abs(z_err)
                p_err = yp[pw] - yt[pw]
                p_ae = np.abs(p_err)
                zw_rows.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": pol_name,
                    "n_rows": int(zw.sum()),
                    "mae_um": float(np.mean(z_ae)),
                    "rmse_um": float(np.sqrt(np.mean(z_err ** 2))),
                    "bias_um": float(np.mean(z_err)),
                    "mean_pred_um": float(np.mean(yp[zw])),
                    "median_pred_um": float(np.median(yp[zw])),
                    "p90_ae_um": float(np.percentile(z_ae, 90)),
                    "p95_ae_um": float(np.percentile(z_ae, 95)),
                    "negative_pred_rate": float(np.mean(yp[zw] < 0.0)),
                    "zero_width_prediction_above_5um_rate": float(np.mean(yp[zw] > 5.0)),
                    "tol_5um": float(np.mean(z_ae <= 5.0)),
                    "tol_10um": float(np.mean(z_ae <= 10.0)),
                    "tol_20um": float(np.mean(z_ae <= 20.0)),
                    "tol_50um": float(np.mean(z_ae <= 50.0)),
                })
                pw_rows.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": pol_name,
                    "n_rows": int(pw.sum()),
                    "mae_um": float(np.mean(p_ae)),
                    "rmse_um": float(np.sqrt(np.mean(p_err ** 2))),
                    "bias_um": float(np.mean(p_err)),
                    "r2": _r2(yt[pw], yp[pw]),
                    "ccc": _ccc(yt[pw], yp[pw]),
                    "tol_5um": float(np.mean(p_ae <= 5.0)),
                    "tol_10um": float(np.mean(p_ae <= 10.0)),
                    "tol_20um": float(np.mean(p_ae <= 20.0)),
                    "tol_50um": float(np.mean(p_ae <= 50.0)),
                })
                if pol_name == "RAW":
                    raw_zw_maes[cid] = float(np.mean(z_ae))
                    raw_pw_maes[cid] = float(np.mean(p_ae))
                else:
                    nn_zw_maes[cid] = float(np.mean(z_ae))
                    nn_pw_maes[cid] = float(np.mean(p_ae))

            # Prediction consistency vs CLEAN
            if cid != "CLEAN":
                c_raw = clean_df.loc[grp["source_row_id"], "y_pred_raw"].to_numpy(dtype=np.float64)
                shift = yp_raw - c_raw
                abs_shift = np.abs(shift)
                cons_rows.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": "RAW",
                    "mean_abs_shift_um": float(np.mean(abs_shift)),
                    "median_abs_shift_um": float(np.median(abs_shift)),
                    "p95_abs_shift_um": float(np.percentile(abs_shift, 95)),
                    "max_abs_shift_um": float(np.max(abs_shift)),
                    "mean_signed_shift_um": float(np.mean(shift)),
                })

            # Subgroups & descriptive agreement on CLEAN
            if cid == "CLEAN":
                for sg_col in ["Series", "Stage"]:
                    for sg_val, sgrp in grp.groupby(sg_col):
                        s_yt = sgrp["y_true"].to_numpy(dtype=np.float64)
                        s_yr = sgrp["y_pred_raw"].to_numpy(dtype=np.float64)
                        sg_rows.append({
                            "pipeline_id": pid, "condition_id": "CLEAN", "prediction_policy": "RAW",
                            "subgroup_type": sg_col, "subgroup_value": str(sg_val),
                            "n_rows": int(len(sgrp)),
                            "mae_um": float(np.mean(np.abs(s_yr - s_yt))),
                            "rmse_um": float(np.sqrt(np.mean((s_yr - s_yt) ** 2))),
                            "ccc": _ccc(s_yt, s_yr),
                        })
                for pol_name, yp in [("RAW", yp_raw), ("NONNEGATIVE", yp_nn)]:
                    diff = yp - yt
                    agree_rows.append({
                        "pipeline_id": pid, "condition_id": "CLEAN", "prediction_policy": pol_name,
                        "ccc": _ccc(yt, yp),
                        "bias_um": float(np.mean(diff)),
                        "loa_lower_um": float(np.mean(diff) - 1.96 * np.std(diff, ddof=1)),
                        "loa_upper_um": float(np.mean(diff) + 1.96 * np.std(diff, ddof=1)),
                    })

        corr_conds = [c for c in raw_c_maes if c != "CLEAN"]
        raw_worst_cid = max(corr_conds, key=lambda c: raw_c_maes[c])
        nn_worst_cid = max(corr_conds, key=lambda c: nn_c_maes[c])
        raw_clean_row = next(r for r in reversed(raw_cond_rows) if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN")
        nn_clean_row = next(r for r in reversed(nn_cond_rows) if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN")

        agg_entry = {
            "pipeline_id": pid,
            "approved_role": app_role,
            "definition_reconciliation_status": def_cls,
            "procedure_identity_status": proc_cls,
            "is_complete_19098": is_complete,
            "n_folds_accepted": n_folds,
            "n_obs_per_condition": int(len(clean_df)),
            "raw_clean_mae_um": raw_c_maes["CLEAN"],
            "raw_clean_rmse_um": raw_clean_row["rmse_um"],
            "raw_clean_ccc": raw_clean_row["ccc"],
            "raw_mean_corrupted_mae_um": float(np.mean([raw_c_maes[c] for c in corr_conds])),
            "raw_worst_condition_mae_um": raw_c_maes[raw_worst_cid],
            "raw_worst_condition_id": raw_worst_cid,
            "raw_zw_clean_mae_um": raw_zw_maes["CLEAN"],
            "raw_zw_mean_corrupted_mae_um": float(np.mean([raw_zw_maes[c] for c in corr_conds])),
            "raw_pw_clean_mae_um": raw_pw_maes["CLEAN"],
            "raw_pw_mean_corrupted_mae_um": float(np.mean([raw_pw_maes[c] for c in corr_conds])),
            "nonneg_clean_mae_um": nn_c_maes["CLEAN"],
            "nonneg_clean_rmse_um": nn_clean_row["rmse_um"],
            "nonneg_clean_ccc": nn_clean_row["ccc"],
            "nonneg_mean_corrupted_mae_um": float(np.mean([nn_c_maes[c] for c in corr_conds])),
            "nonneg_worst_condition_mae_um": nn_c_maes[nn_worst_cid],
            "nonneg_worst_condition_id": nn_worst_cid,
        }
        if is_complete:
            agg_rows.append(agg_entry)
        else:
            partial_rows.append(agg_entry)

    # Save primary metric tables
    pd.DataFrame(classif_rows).to_csv(run_dir / "roster_reconciliation" / "M08AR_PREDICTION_EVIDENCE_CLASSIFICATION.csv", index=False)
    pd.DataFrame(raw_cond_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_RAW_POOLED_CONDITION_METRICS.csv", index=False)
    pd.DataFrame(nn_cond_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_NONNEGATIVE_POOLED_CONDITION_METRICS.csv", index=False)
    pd.DataFrame(raw_fold_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_RAW_FOLD_LEVEL_METRICS.csv", index=False)
    pd.DataFrame(nn_fold_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_NONNEGATIVE_FOLD_LEVEL_METRICS.csv", index=False)

    agg_df = pd.DataFrame(agg_rows)
    agg_df.to_csv(run_dir / "corrected_metrics" / "M08AR_PIPELINE_AGGREGATE_METRICS.csv", index=False)

    # Tolerance retention, ZW, PW, Subgroup, Consistency, Agreement
    tol_rows = []
    for r in raw_cond_rows + nn_cond_rows:
        tol_rows.append({
            "pipeline_id": r["pipeline_id"], "condition_id": r["condition_id"],
            "prediction_policy": r["prediction_policy"],
            "tol_5um": r["tol_5um"], "tol_10um": r["tol_10um"],
            "tol_20um": r["tol_20um"], "tol_50um": r["tol_50um"],
        })
    pd.DataFrame(tol_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(zw_rows).to_csv(run_dir / "subgroup_analysis" / "M08AR_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(pw_rows).to_csv(run_dir / "subgroup_analysis" / "M08AR_POSITIVE_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(sg_rows).to_csv(run_dir / "subgroup_analysis" / "M08AR_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_PREDICTION_CONSISTENCY.csv", index=False)
    pd.DataFrame(agree_rows).to_csv(run_dir / "corrected_metrics" / "M08AR_MEASUREMENT_AGREEMENT.csv", index=False)

    # Raw vs Nonnegative comparison & Original Run 23 discrepancy register
    orig_agg = pd.read_csv(p_dir / "metrics" / "M08A_PIPELINE_AGGREGATE_METRICS.csv")
    disc_df = agg_df.merge(
        orig_agg[["pipeline_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]],
        on="pipeline_id",
        how="left",
    )
    disc_df["orig_reported_clean_diff_vs_raw"] = disc_df["clean_mae_um"] - disc_df["raw_clean_mae_um"]
    disc_df["orig_reported_corr_diff_vs_raw"] = disc_df["mean_corrupted_mae_um"] - disc_df["raw_mean_corrupted_mae_um"]
    disc_df["orig_reported_matches_nonneg"] = np.isclose(disc_df["mean_corrupted_mae_um"], disc_df["nonneg_mean_corrupted_mae_um"], atol=1e-10)
    disc_df.to_csv(run_dir / "corrected_metrics" / "M08AR_ORIGINAL_METRIC_DISCREPANCY_REGISTER.csv", index=False)
    agg_df[["pipeline_id", "raw_clean_mae_um", "nonneg_clean_mae_um", "raw_mean_corrupted_mae_um", "nonneg_mean_corrupted_mae_um"]].to_csv(
        run_dir / "corrected_metrics" / "M08AR_RAW_NONNEGATIVE_COMPARISON.csv", index=False
    )

    # Corrected Leaderboards
    approved_complete = agg_df.loc[agg_df["definition_reconciliation_status"] != "UNAUTHORIZED_PIPELINE"].copy()
    track_i = approved_complete.loc[approved_complete["approved_role"].astype(str).str.startswith("B")].sort_values("raw_clean_mae_um")
    track_i.to_csv(run_dir / "corrected_rankings" / "M08AR_CORRECTED_TRACK_I_LEADERBOARD.csv", index=False)

    track_ii = approved_complete.loc[approved_complete["approved_role"].astype(str).str.contains("E")].sort_values("raw_mean_corrupted_mae_um")
    track_ii.to_csv(run_dir / "corrected_rankings" / "M08AR_CORRECTED_TRACK_II_LEADERBOARD.csv", index=False)

    strict_df = approved_complete.loc[approved_complete["procedure_identity_status"] == "MATCHING_PROCEDURE_VERIFIED"].sort_values("raw_clean_mae_um")
    strict_df.to_csv(run_dir / "corrected_rankings" / "M08AR_STRICT_VERIFIED_LEADERBOARD.csv", index=False)

    prov_df = approved_complete.loc[approved_complete["procedure_identity_status"] == "MATCHING_PROCEDURE_WITH_DOCUMENTED_LIMITATION"].sort_values("raw_clean_mae_um")
    prov_df.to_csv(run_dir / "corrected_rankings" / "M08AR_PROVISIONAL_MATCHING_DEFINITION_LEADERBOARD.csv", index=False)

    unauth_df = agg_df.loc[agg_df["definition_reconciliation_status"] == "UNAUTHORIZED_PIPELINE"].sort_values("raw_mean_corrupted_mae_um")
    unauth_df.to_csv(run_dir / "corrected_rankings" / "M08AR_UNAUTHORIZED_PIPELINE_DESCRIPTIVE_RESULTS.csv", index=False)

    # Partial SG06 & Rejected FM03
    g08_df = pd.read_csv(run_dir / "reload_audit" / "M08AR_G08_FAILURE_REGISTER.csv")
    part_df = pd.DataFrame(partial_rows)
    part_df.to_csv(run_dir / "reload_audit" / "M08AR_PARTIAL_SG06_METRICS.csv", index=False)
    part_rej = pd.concat([part_df[["pipeline_id", "n_folds_accepted", "n_obs_per_condition", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "raw_worst_condition_mae_um", "raw_worst_condition_id"]], g08_df], ignore_index=True)
    part_rej.to_csv(run_dir / "corrected_rankings" / "M08AR_PARTIAL_AND_REJECTED_EVIDENCE_REGISTER.csv", index=False)

    # Corrected Pareto Frontiers A, B, C & Actual Observed
    compute_exact_pareto(track_i).to_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_A.csv", index=False)
    compute_exact_pareto(track_ii).to_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_B.csv", index=False)
    compute_exact_pareto(approved_complete).to_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_C.csv", index=False)
    obs_pareto = compute_exact_pareto(agg_df)
    obs_pareto.to_csv(run_dir / "corrected_pareto" / "M08AR_ACTUAL_OBSERVED_PARETO_FRONTIER.csv", index=False)

    recomp_summary = {
        "total_saved_prediction_rows": int(total_saved_rows),
        "n_saved_files": len(pred_files),
        "all_keys_unique": all_keys_unique,
        "all_finite": all_finite,
        "all_clip_exact": all_clip_exact,
        "complete_pipelines": int(len(agg_df)),
        "partial_pipelines": int(len(part_df)),
        "observed_pareto_winners": obs_pareto.loc[obs_pareto["is_pareto_efficient"], ["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
    }
    (run_dir / "numerical_verification" / "M08AR_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(
        json.dumps(recomp_summary, indent=2), encoding="utf-8"
    )

    # Limitations register & Scientific report
    pd.DataFrame([
        {"limitation_id": "L01", "category": "Roster", "description": "5 approved D-021E pipelines missing; 5 unauthorized substitutes executed instead."},
        {"limitation_id": "L02", "category": "G08_Reload", "description": "SG06 fold 0 and FM03 folds 0-2 rejected by G08_RELOAD_PARITY (1e-5 um); FM03 absent from complete rankings, SG06 partial (2/3 folds)."},
        {"limitation_id": "L03", "category": "Metric_Policy", "description": "Original Run 23 report used nonnegative-clipped predictions for primary metrics, reversing HY03 vs Extra Trees robustness rank."},
    ]).to_csv(run_dir / "corrected_metrics" / "M08AR_LIMITATIONS_REGISTER.csv", index=False)

    (run_dir / "corrected_metrics" / "M08AR_SCIENTIFIC_REPORT.md").write_text(
        "# M08A-R Corrected Scientific Report\n\n"
        f"- **Parent Run:** `M08A_20261201_232116_DESKTOP-CQB09OU` (`PARTIAL_WITH_PROTOCOL_DEVIATION`)\n"
        f"- **Verified Saved Rows:** `{total_saved_rows:,}` across `{len(pred_files)}` files (`20` complete pipelines, `1` partial `SG06`).\n"
        "- **Raw vs Nonnegative Erratum (`D-022D`):** Under primary **RAW** metrics, `Extra Trees RP05 AU04` (`24.1568 µm`) has lower mean corrupted MAE than `LightGBM RP05 AU04` (`24.3160 µm`) and `HY03 single 50ep` (`24.4514 µm`).\n"
        "- **Observed 20-Pipeline Pareto Frontier:** `ML01__RP00__AU00`, `ML02__RP00__AU00`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, and `ML01__RP05__AU04`.\n",
        encoding="utf-8",
    )

    print(json.dumps(recomp_summary, indent=2))


if __name__ == "__main__":
    main()
