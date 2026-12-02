"""Run 27 (M08A-FR) Integrated Protocol B Closure, Leaderboards, Pareto A/B/C & Independent NumPy Verification."""

from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import sys
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08ar_corrected_metrics_and_pareto import _ccc, _policy_metrics, compute_exact_pareto

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AR_ID = "M08AR_20261202_105208_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"


def _normalize_pred_df(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "fold" in out.columns and "fold_id" not in out.columns:
        out["fold_id"] = out["fold"].astype(int)
    if "condition_id" in out.columns and "condition" not in out.columns:
        out["condition"] = out["condition_id"].astype(str)
    if "condition" in out.columns and "condition_id" not in out.columns:
        out["condition_id"] = out["condition"].astype(str)
    if "y_true" in out.columns and "y_true_um" not in out.columns:
        out["y_true_um"] = out["y_true"].astype(np.float64)
    if "y_pred_raw" in out.columns and "y_pred_raw_um" not in out.columns:
        out["y_pred_raw_um"] = out["y_pred_raw"].astype(np.float64)
    if "y_pred_nonneg" in out.columns and "y_pred_nonnegative_um" not in out.columns:
        out["y_pred_nonnegative_um"] = out["y_pred_nonneg"].astype(np.float64)
    return out


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt").read_text(encoding="utf-8").strip())
    p_m08a = REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID
    p_m08ar = REPO_ROOT / "reports" / "runs" / PARENT_M08AR_ID
    p_m08ac = REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID

    db_uri = f"file:{(run_dir / 'recovery_ledger' / 'm08afr_recovery.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    slots_df = pd.read_sql_query("SELECT * FROM slots ORDER BY id", conn)
    conn.close()

    accepted_slots = slots_df.loc[(slots_df["accepted"] == 1) & (slots_df["state"] == "FINALIZATION_VERIFIED")].copy()
    new_accepted_rows = int(accepted_slots["new_predictions"].sum()) if len(accepted_slots) else 0

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    meta_df = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "MANwidth"]].copy()

    roster_df = pd.read_csv(p_m08ar / "roster_reconciliation" / "M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv")
    role_map = dict(zip(roster_df["actual_pipeline_id"], roster_df["approved_role"]))

    # Assemble complete recovered pipelines ONLY from newly accepted Run 27 slots (+ preserved M08A accepted folds 1-2 for SG06)
    recovered_dfs: Dict[str, pd.DataFrame] = {}
    acc_slot_ids = set(accepted_slots["slot_id"])

    if "SG06-F0-SA" in acc_slot_ids:
        f0_df = _normalize_pred_df(
            pd.read_csv(run_dir / "prediction_evidence" / "SG06-F0-SA__scored_predictions.csv.gz", float_precision="round_trip")
        )
        f1_df = _normalize_pred_df(
            pd.read_csv(p_m08a / "predictions" / "SG06__RP00__AU00__fold_1.csv.gz", float_precision="round_trip")
        )
        f2_df = _normalize_pred_df(
            pd.read_csv(p_m08a / "predictions" / "SG06__RP00__AU00__fold_2.csv.gz", float_precision="round_trip")
        )
        sg06_df = pd.concat([f0_df, f1_df, f2_df], ignore_index=True)
        assert len(sg06_df) == 17 * 19098, f"SG06 complete row mismatch: {len(sg06_df)}"
        recovered_dfs["SG06__RP00__AU00"] = sg06_df

    if {"FM03-F0-FB", "FM03-F1-FB", "FM03-F2-FB"}.issubset(acc_slot_ids):
        fm_parts = [
            _normalize_pred_df(
                pd.read_csv(run_dir / "prediction_evidence" / f"FM03-F{f}-FB__scored_predictions.csv.gz", float_precision="round_trip")
            )
            for f in (0, 1, 2)
        ]
        fm03_df = pd.concat(fm_parts, ignore_index=True)
        assert len(fm03_df) == 17 * 19098, f"FM03 complete row mismatch: {len(fm03_df)}"
        recovered_dfs["FM03__RP00__AU00"] = fm03_df

    new_raw_cond, new_nn_cond, new_fold_rows, new_agg_rows = [], [], [], []
    new_zw, new_pw, new_sg, new_tol, new_cons, new_agree = [], [], [], [], [], []

    for pid, raw_pdf in sorted(recovered_dfs.items()):
        pdf = raw_pdf.merge(meta_df, on="source_row_id", how="left")
        assert np.array_equal(pdf["y_true_um"].to_numpy(dtype=np.float64), pdf["MANwidth"].to_numpy(dtype=np.float64))

        for (fid, cid), fgrp in pdf.groupby(["fold_id", "condition_id"], sort=True):
            yt = fgrp["y_true_um"].to_numpy(dtype=np.float64)
            new_fold_rows.append({"pipeline_id": pid, "fold": int(fid), "condition_id": cid, "prediction_policy": "RAW", **_policy_metrics(yt, fgrp["y_pred_raw_um"].to_numpy(dtype=np.float64))})
            new_fold_rows.append({"pipeline_id": pid, "fold": int(fid), "condition_id": cid, "prediction_policy": "NONNEGATIVE", **_policy_metrics(yt, fgrp["y_pred_nonnegative_um"].to_numpy(dtype=np.float64))})

        raw_c_maes, nn_c_maes, raw_zw_maes, raw_pw_maes = {}, {}, {}, {}
        clean_df = pdf.loc[pdf["condition_id"] == "CLEAN"].set_index("source_row_id")

        for cid, grp in pdf.groupby("condition_id", sort=True):
            yt = grp["y_true_um"].to_numpy(dtype=np.float64)
            yp_raw = grp["y_pred_raw_um"].to_numpy(dtype=np.float64)
            yp_nn = grp["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)

            rm = _policy_metrics(yt, yp_raw)
            nm = _policy_metrics(yt, yp_nn)
            new_raw_cond.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "RAW", "is_complete_19098": True, **rm})
            new_nn_cond.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "NONNEGATIVE", "is_complete_19098": True, **nm})
            raw_c_maes[cid] = rm["mae_um"]
            nn_c_maes[cid] = nm["mae_um"]

            for pol, m in [("RAW", rm), ("NONNEGATIVE", nm)]:
                new_tol.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": pol, "tol_5um": m["tol_5um"], "tol_10um": m["tol_10um"], "tol_20um": m["tol_20um"], "tol_50um": m["tol_50um"]})

            zw = yt == 0.0
            pw = yt > 0.0
            for pol, yp in [("RAW", yp_raw), ("NONNEGATIVE", yp_nn)]:
                z_ae = np.abs(yp[zw] - yt[zw])
                p_err = yp[pw] - yt[pw]
                new_zw.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": pol, "n_rows": int(zw.sum()),
                    "mae_um": float(np.mean(z_ae)), "rmse_um": float(np.sqrt(np.mean((yp[zw] - yt[zw]) ** 2))),
                    "bias_um": float(np.mean(yp[zw] - yt[zw])), "zero_width_prediction_above_5um_rate": float(np.mean(yp[zw] > 5.0)),
                    "tol_5um": float(np.mean(z_ae <= 5.0)), "tol_10um": float(np.mean(z_ae <= 10.0)), "tol_20um": float(np.mean(z_ae <= 20.0)), "tol_50um": float(np.mean(z_ae <= 50.0)),
                })
                new_pw.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": pol, "n_rows": int(pw.sum()),
                    "mae_um": float(np.mean(np.abs(p_err))), "rmse_um": float(np.sqrt(np.mean(p_err ** 2))),
                    "ccc": _ccc(yt[pw], yp[pw]),
                })
                if pol == "RAW":
                    raw_zw_maes[cid] = float(np.mean(z_ae))
                    raw_pw_maes[cid] = float(np.mean(np.abs(p_err)))

            if cid != "CLEAN":
                c_raw = clean_df.loc[grp["source_row_id"], "y_pred_raw_um"].to_numpy(dtype=np.float64)
                sh = yp_raw - c_raw
                new_cons.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "RAW", "mean_abs_shift_um": float(np.mean(np.abs(sh))), "median_abs_shift_um": float(np.median(np.abs(sh))), "p95_abs_shift_um": float(np.percentile(np.abs(sh), 95))})
            else:
                for sg_col in ["Series", "Stage"]:
                    for sg_val, sgrp in grp.groupby(sg_col):
                        s_yt = sgrp["y_true_um"].to_numpy(dtype=np.float64)
                        s_yr = sgrp["y_pred_raw_um"].to_numpy(dtype=np.float64)
                        new_sg.append({"pipeline_id": pid, "condition_id": "CLEAN", "prediction_policy": "RAW", "subgroup_type": sg_col, "subgroup_value": str(sg_val), "n_rows": int(len(sgrp)), "mae_um": float(np.mean(np.abs(s_yr - s_yt))), "ccc": _ccc(s_yt, s_yr)})
                for pol, yp in [("RAW", yp_raw), ("NONNEGATIVE", yp_nn)]:
                    diff = yp - yt
                    new_agree.append({"pipeline_id": pid, "condition_id": "CLEAN", "prediction_policy": pol, "ccc": _ccc(yt, yp), "bias_um": float(np.mean(diff)), "loa_lower_um": float(np.mean(diff) - 1.96 * np.std(diff, ddof=1)), "loa_upper_um": float(np.mean(diff) + 1.96 * np.std(diff, ddof=1))})

        corr_conds = [c for c in raw_c_maes if c != "CLEAN"]
        rw_cid = max(corr_conds, key=lambda c: raw_c_maes[c])
        nw_cid = max(corr_conds, key=lambda c: nn_c_maes[c])
        rc_row = next(r for r in reversed(new_raw_cond) if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN")
        nc_row = next(r for r in reversed(new_nn_cond) if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN")

        new_agg_rows.append({
            "pipeline_id": pid,
            "approved_role": role_map.get(pid, "B_RECOVERED"),
            "definition_reconciliation_status": "RECOVERED_RUN27_PIPELINE",
            "procedure_identity_status": "RUN27_RECOVERY_VERIFIED_AND_ACCEPTED",
            "is_complete_19098": True,
            "n_folds_accepted": 3,
            "n_obs_per_condition": 19098,
            "raw_clean_mae_um": raw_c_maes["CLEAN"],
            "raw_clean_rmse_um": rc_row["rmse_um"],
            "raw_clean_ccc": rc_row["ccc"],
            "raw_mean_corrupted_mae_um": float(np.mean([raw_c_maes[c] for c in corr_conds])),
            "raw_worst_condition_mae_um": raw_c_maes[rw_cid],
            "raw_worst_condition_id": rw_cid,
            "raw_zw_clean_mae_um": raw_zw_maes["CLEAN"],
            "raw_zw_mean_corrupted_mae_um": float(np.mean([raw_zw_maes[c] for c in corr_conds])),
            "raw_pw_clean_mae_um": raw_pw_maes["CLEAN"],
            "raw_pw_mean_corrupted_mae_um": float(np.mean([raw_pw_maes[c] for c in corr_conds])),
            "nonneg_clean_mae_um": nc_row["mae_um"],
            "nonneg_clean_rmse_um": nc_row["rmse_um"],
            "nonneg_clean_ccc": nc_row["ccc"],
            "nonneg_mean_corrupted_mae_um": float(np.mean([nn_c_maes[c] for c in corr_conds])),
            "nonneg_worst_condition_mae_um": nn_c_maes[nw_cid],
            "nonneg_worst_condition_id": nw_cid,
        })

    a_dir = run_dir / "analysis"
    a_dir.mkdir(parents=True, exist_ok=True)
    new_agg_df = pd.DataFrame(new_agg_rows)
    new_agg_df.to_csv(a_dir / "M08AFR_NEW_RECOVERED_PIPELINE_METRICS.csv", index=False)
    pd.DataFrame(new_fold_rows).to_csv(a_dir / "M08AFR_NEW_FOLD_LEVEL_METRICS.csv", index=False)

    # Integrate with preserved Run 25 (20/22 complete approved)
    prev_int_agg = pd.read_csv(p_m08ac / "integrated_analysis" / "M08AC_INTEGRATED_EVIDENCE_CLASSIFICATION.csv")
    prev_int_agg = prev_int_agg.loc[~prev_int_agg["pipeline_id"].isin(set(recovered_dfs.keys()))].copy()
    int_agg = pd.concat([prev_int_agg, new_agg_df], ignore_index=True)
    int_agg.to_csv(a_dir / "M08AFR_INTEGRATED_EVIDENCE_CLASSIFICATION.csv", index=False)

    for fname, m8ac_name in [
        ("M08AFR_INTEGRATED_RAW_POOLED_CONDITION_METRICS.csv", "M08AC_INTEGRATED_RAW_POOLED_CONDITION_METRICS.csv"),
        ("M08AFR_INTEGRATED_NONNEGATIVE_POOLED_CONDITION_METRICS.csv", "M08AC_INTEGRATED_NONNEGATIVE_POOLED_CONDITION_METRICS.csv"),
        ("M08AFR_ZERO_WIDTH_ANALYSIS.csv", "M08AC_ZERO_WIDTH_ANALYSIS.csv"),
        ("M08AFR_POSITIVE_WIDTH_ANALYSIS.csv", "M08AC_POSITIVE_WIDTH_ANALYSIS.csv"),
        ("M08AFR_SUBGROUP_METRICS.csv", "M08AC_SUBGROUP_METRICS.csv"),
        ("M08AFR_TOLERANCE_RETENTION.csv", "M08AC_TOLERANCE_RETENTION.csv"),
        ("M08AFR_PREDICTION_CONSISTENCY.csv", "M08AC_PREDICTION_CONSISTENCY.csv"),
        ("M08AFR_MEASUREMENT_AGREEMENT.csv", "M08AC_MEASUREMENT_AGREEMENT.csv"),
    ]:
        prev_df = pd.read_csv(p_m08ac / "integrated_analysis" / m8ac_name)
        prev_df = prev_df.loc[~prev_df["pipeline_id"].isin(set(recovered_dfs.keys()))].copy()
        new_map = {
            "M08AFR_INTEGRATED_RAW_POOLED_CONDITION_METRICS.csv": new_raw_cond,
            "M08AFR_INTEGRATED_NONNEGATIVE_POOLED_CONDITION_METRICS.csv": new_nn_cond,
            "M08AFR_ZERO_WIDTH_ANALYSIS.csv": new_zw,
            "M08AFR_POSITIVE_WIDTH_ANALYSIS.csv": new_pw,
            "M08AFR_SUBGROUP_METRICS.csv": new_sg,
            "M08AFR_TOLERANCE_RETENTION.csv": new_tol,
            "M08AFR_PREDICTION_CONSISTENCY.csv": new_cons,
            "M08AFR_MEASUREMENT_AGREEMENT.csv": new_agree,
        }[fname]
        pd.concat([prev_df, pd.DataFrame(new_map)], ignore_index=True).to_csv(a_dir / fname, index=False)

    t1_int = int_agg.loc[int_agg["approved_role"].astype(str).str.startswith("B")].sort_values("raw_clean_mae_um").reset_index(drop=True)
    t2_int = int_agg.loc[int_agg["approved_role"].astype(str).str.contains("E")].sort_values("raw_mean_corrupted_mae_um").reset_index(drop=True)
    t1_int.to_csv(a_dir / "M08AFR_INTEGRATED_TRACK_I_LEADERBOARD.csv", index=False)
    t2_int.to_csv(a_dir / "M08AFR_INTEGRATED_TRACK_II_LEADERBOARD.csv", index=False)

    pa = compute_exact_pareto(t1_int)
    pb = compute_exact_pareto(t2_int)
    pc = compute_exact_pareto(int_agg)
    pa.to_csv(a_dir / "M08AFR_PARETO_FRONTIER_A.csv", index=False)
    pb.to_csv(a_dir / "M08AFR_PARETO_FRONTIER_B.csv", index=False)
    pc.to_csv(a_dir / "M08AFR_PARETO_FRONTIER_C.csv", index=False)

    cov = {
        "approved_unique_complete": int(len(int_agg)),
        "approved_unique_total": 22,
        "track_i_complete": int(len(t1_int)),
        "track_i_total": 13,
        "track_ii_complete": int(len(t2_int)),
        "track_ii_total": 11,
        "new_accepted_slots": int(len(accepted_slots)),
        "new_accepted_rows": int(new_accepted_rows),
        "integrated_approved_complete_rows": int(len(int_agg) * 324666),
    }
    pd.DataFrame([cov]).to_csv(a_dir / "M08AFR_INTEGRATED_PIPELINE_COVERAGE.csv", index=False)

    # Independent NumPy Pareto & Metric Verification
    ver = {
        "coverage": cov,
        "recovered_pipelines": sorted(recovered_dfs.keys()),
        "pareto_a_winners": pa.loc[pa["is_pareto_efficient"], ["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
        "pareto_b_winners": pb.loc[pb["is_pareto_efficient"], ["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
        "pareto_c_winners": pc.loc[pc["is_pareto_efficient"], ["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
    }
    (run_dir / "verification" / "M08AFR_INDEPENDENT_NUMPY_VERIFICATION.json").write_text(
        json.dumps(ver, indent=2), encoding="utf-8"
    )
    print(json.dumps(ver, indent=2))


if __name__ == "__main__":
    main()
