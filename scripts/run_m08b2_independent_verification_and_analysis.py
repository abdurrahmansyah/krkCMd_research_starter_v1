"""Run 30 (M08B2) Stages H/I: Independent Verification, Observation-Pooled & Series-Balanced Metrics, Matched Joins & Pareto."""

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
LOSO_MANIFEST = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"
PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"
PARENT_M08AFR_ID = "M08AFR_20261202_150110_DESKTOP-CQB09OU"
PARENT_M08B1_ID = "M08B1_20261203_163201_DESKTOP-CQB09OU"

TRACK_I_SUBSET = {"ML01__RP00__AU00", "FM03__RP00__AU00", "SG06__RP00__AU00"}
TRACK_II_SUBSET = {"ML01__RP00__AU00", "ML01__RP05__AU02", "ML01__RP05__AU04", "ML01__RP02__AU04", "DL03__RP05__AU03", "HY03_SINGLE_RAW__RP00__AU04_UM01"}


def _norm_hist(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "condition" in out.columns and "condition_id" not in out.columns:
        out["condition_id"] = out["condition"].astype(str)
    if "y_true" in out.columns and "y_true_um" not in out.columns:
        out["y_true_um"] = out["y_true"].astype(np.float64)
    if "y_pred_raw" in out.columns and "y_pred_raw_um" not in out.columns:
        out["y_pred_raw_um"] = out["y_pred_raw"].astype(np.float64)
    return out[["pipeline_id", "condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]]


def _load_3fold(pid: str) -> pd.DataFrame:
    p_a = REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID / "predictions"
    p_fr = REPO_ROOT / "reports" / "runs" / PARENT_M08AFR_ID / "prediction_evidence"
    if pid in {"ML01__RP00__AU00", "ML01__RP05__AU04", "HY03_SINGLE_RAW__RP00__AU04_UM01"}:
        parts = [_norm_hist(pd.read_csv(p_a / f"{pid}__fold_{f}.csv.gz", float_precision="round_trip")) for f in (0, 1, 2)]
    elif pid in {"ML01__RP05__AU02", "ML01__RP02__AU04", "DL03__RP05__AU03"}:
        idx = pd.read_csv(REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID / "accepted_index" / "M08AC_ACCEPTED_EVIDENCE_INDEX.csv")
        paths = sorted(idx.loc[idx["pipeline_id"] == pid, "scored_predictions_csv"].tolist())
        parts = [_norm_hist(pd.read_csv(p, float_precision="round_trip")) for p in paths]
    elif pid == "SG06__RP00__AU00":
        parts = [
            _norm_hist(pd.read_csv(p_fr / "SG06-F0-SA__scored_predictions.csv.gz", float_precision="round_trip")),
            _norm_hist(pd.read_csv(p_a / "SG06__RP00__AU00__fold_1.csv.gz", float_precision="round_trip")),
            _norm_hist(pd.read_csv(p_a / "SG06__RP00__AU00__fold_2.csv.gz", float_precision="round_trip")),
        ]
    elif pid == "FM03__RP00__AU00":
        parts = [_norm_hist(pd.read_csv(p_fr / f"FM03-F{f}-FB__scored_predictions.csv.gz", float_precision="round_trip")) for f in (0, 1, 2)]
    else:
        raise ValueError(f"Unknown 3-fold source: {pid}")
    return pd.concat(parts, ignore_index=True)


def _load_5fold_if_complete(pid: str) -> pd.DataFrame | None:
    p_b1 = REPO_ROOT / "reports" / "runs" / PARENT_M08B1_ID / "predictions"
    files = sorted(p_b1.glob(f"{pid}__F*__scored_predictions.csv.gz"))
    if len(files) < 5:
        return None
    return pd.concat([_norm_hist(pd.read_csv(f, float_precision="round_trip")) for f in files], ignore_index=True)


def _width_range(v: float) -> str:
    if v == 0.0:
        return "0_zero"
    if v <= 50.0:
        return "1_(0,50]"
    if v <= 150.0:
        return "2_(50,150]"
    return "3_gt150"


def _export_execution_registers(run_dir: Path, att_df: pd.DataFrame) -> None:
    pl_dir = run_dir / "persistent_ledger"
    att_df[["slot_id", "pipeline_id", "model_id", "fold_id", "heldout_series", "state", "fit_started", "fit_returned", "fm03_primary_ctx_started", "fm03_total_ctx_completed", "loads_started", "loads_verified", "probe_calls_completed", "eval_conditions", "new_predictions"]].to_csv(
        pl_dir / "M08B2_ACTUAL_OPERATION_COUNTS.csv", index=False
    )
    att_df[["slot_id", "state", "started_utc", "precommit_elapsed_sec", "complete_elapsed_sec", "fit_started", "new_predictions"]].to_csv(
        pl_dir / "M08B2_COMPLETE_ATTEMPT_ACCOUNTING.csv", index=False
    )
    (pl_dir / "M08B2_SCIENTIFIC_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({
            "attempts_registered": int(len(att_df)),
            "attempts_finalized": int((att_df["state"] == "FINALIZATION_VERIFIED").sum()),
            "fit_started": int(att_df["fit_started"].sum()),
            "fit_returned": int(att_df["fit_returned"].sum()),
            "fm03_primary_ctx_started": int(att_df["fm03_primary_ctx_started"].sum()),
            "fm03_total_ctx_completed": int(att_df["fm03_total_ctx_completed"].sum()),
            "eval_conditions": int(att_df["eval_conditions"].sum()),
            "new_predictions": int(att_df["new_predictions"].sum()),
            "cumulative_elapsed_sec": float(att_df["complete_elapsed_sec"].fillna(0.0).sum()),
            "cumulative_cap_sec": 43200.0,
        }, indent=2),
        encoding="utf-8",
    )

    art_r, fm_r, proc_r, trn_r, opt_r, pr_r, disc_r, g08_r, gate_r, tx_r, imm_r, res_r, rej_r, xw_r = [], [], [], [], [], [], [], [], [], [], [], [], [], []
    for _, r in att_df.iterrows():
        sid = r["slot_id"]
        adir = run_dir / "attempts" / sid / "attempt_001"
        ps = json.loads((adir / "probe_summary.json").read_text(encoding="utf-8")) if (adir / "probe_summary.json").is_file() else {}
        g08 = json.loads((adir / "g08_verification.json").read_text(encoding="utf-8")) if (adir / "g08_verification.json").is_file() else {}
        re = json.loads((adir / "resource_evidence.json").read_text(encoding="utf-8")) if (adir / "resource_evidence.json").is_file() else {}
        xw = json.loads((adir / "g01_g16_postcommit_crosswalk.json").read_text(encoding="utf-8")) if (adir / "g01_g16_postcommit_crosswalk.json").is_file() else []
        xw_r.extend(xw)

        if r["model_id"] == "FM03":
            fm_r.append({"slot_id": sid, "fold_id": r["fold_id"], "heldout_series": r["heldout_series"], "context_constructions": ps.get("context_constructions"), "checkpoint_sha256": ps.get("checkpoint_sha256")})
        else:
            art_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "artifact_path": ps.get("artifact_path"), "artifact_sha256": ps.get("artifact_sha256")})

        proc_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "device": ps.get("device"), "actual_epochs": ps.get("actual_epochs"), "trainable_params": ps.get("trainable_params")})
        if ps.get("actual_epochs") is not None:
            trn_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "actual_epochs": ps.get("actual_epochs")})
        if ps.get("optimizer_steps") is not None:
            opt_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "measured_optimizer_steps": ps.get("optimizer_steps")})
        for cmp in g08.get("comparisons", []):
            disc_r.append({"slot_id": sid, "model_id": r["model_id"], **cmp})
        pr_r.append({"slot_id": sid, "model_id": r["model_id"], "passed": g08.get("passed")})
        g08_r.append({"slot_id": sid, "model_id": r["model_id"], "passed": g08.get("passed"), "tolerance_um": g08.get("tolerance_um")})
        gate_r.append({"slot_id": sid, "state": r["state"], "g01_g16_passed": all(g.get("passed") for g in xw) if xw else False})
        tx_r.append({"slot_id": sid, "accepted": r["accepted"], "published": r["published"], "finalized": r["finalized"], "transaction_sha256": r["transaction_sha256"]})
        imm_r.append({"slot_id": sid, "precommit_sha": r["precommit_gate_sha256"], "tx_sha": r["transaction_sha256"], "postcommit_sha": r["postcommit_sha256"], "pub_sha": r["publication_sha256"], "acc_sha": r["accounting_sha256"]})
        res_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "complete_elapsed_sec": r["complete_elapsed_sec"], "peak_cuda_alloc_mb": re.get("peak_cuda_alloc_mb"), "peak_vram_delta_mib": re.get("peak_vram_delta_mib")})
        if r["state"] != "FINALIZATION_VERIFIED":
            rej_r.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "state": r["state"]})

    for name, rows in [
        ("M08B2_FITTED_ARTIFACT_REGISTER.csv", art_r), ("M08B2_FOUNDATION_CONTEXT_REGISTER.csv", fm_r),
        ("M08B2_EFFECTIVE_PROCEDURE_REGISTER.csv", proc_r), ("M08B2_TRAINING_HISTORY_REGISTER.csv", trn_r),
        ("M08B2_OPTIMIZER_EXPOSURE_REGISTER.csv", opt_r), ("M08B2_NUMERICAL_PROBE_REGISTER.csv", pr_r),
        ("M08B2_NUMERICAL_DISCREPANCY_METRICS.csv", disc_r), ("M08B2_G08_READINESS_REGISTER.csv", g08_r),
        ("M08B2_ACCEPTANCE_GATE_REGISTER.csv", gate_r), ("M08B2_ACCEPTANCE_TRANSACTION_REGISTER.csv", tx_r),
        ("M08B2_IMMUTABLE_EVIDENCE_VERIFICATION.csv", imm_r), ("M08B2_G01_G16_CROSSWALK.csv", xw_r),
    ]:
        pd.DataFrame(rows).to_csv(pl_dir / name, index=False)
    pd.DataFrame(res_r).to_csv(run_dir / "resource_evidence" / "M08B2_RESOURCE_USAGE.csv", index=False)
    pd.DataFrame(rej_r).to_csv(run_dir / "rejected_evidence" / "M08B2_REJECTED_EVIDENCE_REGISTER.csv", index=False)


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt").read_text(encoding="utf-8").strip())
    allowlist = json.loads((run_dir / "authorization" / "M08B2_FROZEN_SCIENTIFIC_ALLOWLIST.json").read_text(encoding="utf-8"))

    db_uri = f"file:{(run_dir / 'persistent_ledger' / 'm08b2_scientific_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    conn.close()
    _export_execution_registers(run_dir, att_df)

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    split_df = pd.read_csv(LOSO_MANIFEST)[["source_row_id", "image_group"]]
    meta_map = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "MANwidth"]].merge(split_df, on="source_row_id", how="left")
    meta_map["width_range"] = meta_map["MANwidth"].map(_width_range)

    acc_df = att_df.loc[(att_df["accepted"] == 1) & (att_df["state"] == "FINALIZATION_VERIFIED")].copy()
    complete_pids, partial_rows = [], []
    pooled_raw_rows, sb_raw_rows, nn_rows, cond_rows, ser_rows, ser_cond_rows, worst_sc_rows = [], [], [], [], [], [], []
    zw_pw_rows, tol_rows, sg_rows, cons_rows = [], [], [], []
    m3_rows, m5_rows, stab_rows, gap_rows, rg_rows = [], [], [], [], []

    total_verified_rows = 0
    all_keys_ok = True
    all_man_ok = True
    all_clip_ok = True

    for pid in sorted(allowlist["pipelines"].keys()):
        p_att = acc_df.loc[acc_df["pipeline_id"] == pid].sort_values("fold_id")
        if len(p_att) < 4:
            partial_rows.append({"pipeline_id": pid, "accepted_folds": int(len(p_att)), "status": "PARTIAL" if len(p_att) > 0 else "NOT_ACCEPTED"})
            continue

        dfs = [pd.read_csv(run_dir / "predictions" / f"{r['slot_id']}__scored_predictions.csv.gz", float_precision="round_trip") for _, r in p_att.iterrows()]
        pdf = pd.concat(dfs, ignore_index=True)
        total_verified_rows += len(pdf)
        if len(pdf) != 17 * 19098 or pdf.duplicated(subset=["pipeline_id", "fold_id", "condition_id", "source_row_id"]).any():
            all_keys_ok = False
            continue
        pdf = pdf.merge(meta_map[["source_row_id", "image_group", "MANwidth", "width_range"]], on="source_row_id", how="left")
        if not np.array_equal(pdf["y_true_um"].to_numpy(dtype=np.float64), pdf["MANwidth"].to_numpy(dtype=np.float64)):
            all_man_ok = False
        if not np.array_equal(pdf["y_pred_nonnegative_um"].to_numpy(dtype=np.float64), np.maximum(0.0, pdf["y_pred_raw_um"].to_numpy(dtype=np.float64))):
            all_clip_ok = False

        complete_pids.append(pid)
        role_id = allowlist["pipelines"][pid]["role_id"]

        # Observation-pooled condition metrics
        raw_c_maes, nn_c_maes = {}, {}
        clean_idx = pdf.loc[pdf["condition_id"] == "CLEAN"].set_index("source_row_id")
        for cid, grp in pdf.groupby("condition_id", sort=True):
            yt = grp["y_true_um"].to_numpy(dtype=np.float64)
            yp_r = grp["y_pred_raw_um"].to_numpy(dtype=np.float64)
            yp_n = grp["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            rm = _policy_metrics(yt, yp_r)
            nm = _policy_metrics(yt, yp_n)
            raw_c_maes[cid] = rm["mae_um"]
            nn_c_maes[cid] = nm["mae_um"]
            cond_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "RAW", **rm})
            cond_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": "NONNEGATIVE", **nm})
            for pol, m in (("RAW", rm), ("NONNEGATIVE", nm)):
                tol_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": pol, "tol_5um": m["tol_5um"], "tol_10um": m["tol_10um"], "tol_20um": m["tol_20um"], "tol_50um": m["tol_50um"]})
            zw, pw = yt == 0.0, yt > 0.0
            for pol, yp in (("RAW", yp_r), ("NONNEGATIVE", yp_n)):
                zw_pw_rows.append({"pipeline_id": pid, "condition_id": cid, "prediction_policy": pol, "zw_mae_um": float(np.mean(np.abs(yp[zw] - yt[zw]))), "zw_above_5um_rate": float(np.mean(yp[zw] > 5.0)), "pw_mae_um": float(np.mean(np.abs(yp[pw] - yt[pw]))), "pw_ccc": _ccc(yt[pw], yp[pw])})
            if cid != "CLEAN":
                c_raw = clean_idx.loc[grp["source_row_id"], "y_pred_raw_um"].to_numpy(dtype=np.float64)
                sh = np.abs(yp_r - c_raw)
                cons_rows.append({"pipeline_id": pid, "condition_id": cid, "mean_abs_shift_um": float(np.mean(sh)), "median_abs_shift_um": float(np.median(sh)), "p95_abs_shift_um": float(np.percentile(sh, 95))})
            else:
                for sg_col in ("Series", "Stage", "width_range", "image_group"):
                    for sg_val, sgrp in grp.groupby(sg_col):
                        s_yt = sgrp["y_true_um"].to_numpy(dtype=np.float64)
                        s_yr = sgrp["y_pred_raw_um"].to_numpy(dtype=np.float64)
                        sg_rows.append({"pipeline_id": pid, "subgroup_type": sg_col, "subgroup_value": str(sg_val), "n_rows": int(len(sgrp)), "raw_mae_um": float(np.mean(np.abs(s_yr - s_yt))), "raw_ccc": _ccc(s_yt, s_yr)})

        corr_conds = [c for c in raw_c_maes if c != "CLEAN"]
        rw_c = max(corr_conds, key=lambda c: raw_c_maes[c])
        nw_c = max(corr_conds, key=lambda c: nn_c_maes[c])
        rc_m = next(r for r in cond_rows if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN" and r["prediction_policy"] == "RAW")
        nc_m = next(r for r in cond_rows if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN" and r["prediction_policy"] == "NONNEGATIVE")

        pooled_entry = {
            "pipeline_id": pid, "role_id": role_id,
            "raw_clean_mae_um": raw_c_maes["CLEAN"], "raw_clean_rmse_um": rc_m["rmse_um"], "raw_clean_ccc": rc_m["ccc"],
            "raw_mean_corrupted_mae_um": float(np.mean([raw_c_maes[c] for c in corr_conds])),
            "raw_worst_condition_mae_um": raw_c_maes[rw_c], "raw_worst_condition_id": rw_c,
        }
        pooled_raw_rows.append(pooled_entry)
        nn_rows.append({
            "pipeline_id": pid, "role_id": role_id,
            "nonneg_clean_mae_um": nn_c_maes["CLEAN"], "nonneg_clean_rmse_um": nc_m["rmse_um"], "nonneg_clean_ccc": nc_m["ccc"],
            "nonneg_mean_corrupted_mae_um": float(np.mean([nn_c_maes[c] for c in corr_conds])),
            "nonneg_worst_condition_mae_um": nn_c_maes[nw_c], "nonneg_worst_condition_id": nw_c,
        })

        # Series-level & Series-balanced metrics
        ser_clean_maes, ser_clean_mses, ser_clean_cccs = [], [], []
        ser_corr_means = {}
        sc_maes_by_cond: Dict[str, List[float]] = {c: [] for c in corr_conds}
        best_sc = (-1.0, "", "")
        for ser, sgrp in pdf.groupby("heldout_series", sort=True):
            c_sub = sgrp.loc[sgrp["condition_id"] == "CLEAN"]
            cm = _policy_metrics(c_sub["y_true_um"].to_numpy(dtype=np.float64), c_sub["y_pred_raw_um"].to_numpy(dtype=np.float64))
            ser_clean_maes.append(cm["mae_um"])
            ser_clean_mses.append(cm["rmse_um"] ** 2)
            ser_clean_cccs.append(cm["ccc"])
            s_corr_vals = []
            for cid in corr_conds:
                cg = sgrp.loc[sgrp["condition_id"] == cid]
                mval = float(np.mean(np.abs(cg["y_pred_raw_um"].to_numpy(dtype=np.float64) - cg["y_true_um"].to_numpy(dtype=np.float64))))
                sc_maes_by_cond[cid].append(mval)
                s_corr_vals.append(mval)
                ser_cond_rows.append({"pipeline_id": pid, "heldout_series": ser, "condition_id": cid, "mae_um": mval})
                if mval > best_sc[0]:
                    best_sc = (mval, ser, cid)
            ser_corr_means[ser] = float(np.mean(s_corr_vals))
            ser_rows.append({"pipeline_id": pid, "role_id": role_id, "heldout_series": ser, "n_rows": int(len(c_sub)), "clean_mae_um": cm["mae_um"], "clean_rmse_um": cm["rmse_um"], "clean_ccc": cm["ccc"], "mean_corrupted_mae_um": ser_corr_means[ser]})

        sb_corr_cond_maes = {cid: float(np.mean(vals)) for cid, vals in sc_maes_by_cond.items()}
        sb_worst_cid = max(corr_conds, key=lambda c: sb_corr_cond_maes[c])
        sb_raw_rows.append({
            "pipeline_id": pid, "role_id": role_id,
            "raw_clean_mae_um": float(np.mean(ser_clean_maes)),
            "equal_series_clean_rmse_um": float(np.sqrt(np.mean(ser_clean_mses))),
            "macro_series_clean_ccc": float(np.mean(ser_clean_cccs)),
            "raw_mean_corrupted_mae_um": float(np.mean(list(sb_corr_cond_maes.values()))),
            "sb_worst_condition_mae_um": sb_corr_cond_maes[sb_worst_cid], "sb_worst_condition_id": sb_worst_cid,
            "worst_series_clean_mae_um": float(max(ser_clean_maes)),
            "worst_series_corrupted_mae_um": float(max(ser_corr_means.values())),
        })
        worst_sc_rows.append({"pipeline_id": pid, "role_id": role_id, "worst_series": best_sc[1], "worst_condition": best_sc[2], "worst_series_condition_mae_um": best_sc[0]})

        # Matched 3-fold join
        h3 = _load_3fold(pid)
        j3 = pdf[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]].merge(h3[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]], on=["condition_id", "source_row_id"], suffixes=("_loso", "_3f"))
        assert len(j3) == 17 * 19098
        h3_maes = {}
        for cid, grp in j3.groupby("condition_id", sort=True):
            yt = grp["y_true_um_3f"].to_numpy(dtype=np.float64)
            p3 = grp["y_pred_raw_um_3f"].to_numpy(dtype=np.float64)
            pl = grp["y_pred_raw_um_loso"].to_numpy(dtype=np.float64)
            h3_maes[cid] = float(np.mean(np.abs(p3 - yt)))
            adiff = np.abs(pl - p3)
            stab_rows.append({"pipeline_id": pid, "protocol_pair": "LOSO_vs_3F", "condition_id": cid, "mean_abs_pred_diff_um": float(np.mean(adiff)), "median_abs_pred_diff_um": float(np.median(adiff)), "p95_abs_pred_diff_um": float(np.percentile(adiff, 95))})
        h3_clean = h3_maes["CLEAN"]
        h3_mcorr = float(np.mean([h3_maes[c] for c in corr_conds]))
        h3_worst = float(max([h3_maes[c] for c in corr_conds]))
        m3_rows.append({"pipeline_id": pid, "role_id": role_id, "clean_3f_um": h3_clean, "clean_loso_um": pooled_entry["raw_clean_mae_um"], "corrupted_3f_um": h3_mcorr, "corrupted_loso_um": pooled_entry["raw_mean_corrupted_mae_um"], "worst_3f_um": h3_worst, "worst_loso_um": pooled_entry["raw_worst_condition_mae_um"]})
        gap_rows.append({"pipeline_id": pid, "role_id": role_id, "clean_gap_loso_minus_3f_um": pooled_entry["raw_clean_mae_um"] - h3_clean, "corrupted_gap_loso_minus_3f_um": pooled_entry["raw_mean_corrupted_mae_um"] - h3_mcorr, "worst_gap_loso_minus_3f_um": pooled_entry["raw_worst_condition_mae_um"] - h3_worst})
        rg_rows.append({"pipeline_id": pid, "role_id": role_id, "deg_3f_um": h3_mcorr - h3_clean, "deg_loso_um": pooled_entry["raw_mean_corrupted_mae_um"] - pooled_entry["raw_clean_mae_um"], "delta_deg_loso_minus_3f_um": (pooled_entry["raw_mean_corrupted_mae_um"] - pooled_entry["raw_clean_mae_um"]) - (h3_mcorr - h3_clean)})

        # Matched 5-fold join (complete pipelines only)
        h5 = _load_5fold_if_complete(pid)
        if h5 is not None:
            j5 = pdf[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]].merge(h5[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]], on=["condition_id", "source_row_id"], suffixes=("_loso", "_5f"))
            assert len(j5) == 17 * 19098
            h5_maes = {cid: float(np.mean(np.abs(g["y_pred_raw_um_5f"] - g["y_true_um_5f"]))) for cid, g in j5.groupby("condition_id")}
            m5_rows.append({"pipeline_id": pid, "role_id": role_id, "clean_5f_um": h5_maes["CLEAN"], "clean_loso_um": pooled_entry["raw_clean_mae_um"], "delta_clean_um": pooled_entry["raw_clean_mae_um"] - h5_maes["CLEAN"], "corrupted_5f_um": float(np.mean([h5_maes[c] for c in corr_conds])), "corrupted_loso_um": pooled_entry["raw_mean_corrupted_mae_um"], "delta_corrupted_um": pooled_entry["raw_mean_corrupted_mae_um"] - float(np.mean([h5_maes[c] for c in corr_conds]))})

    sa_dir = run_dir / "scientific_analysis"
    mp_dir = run_dir / "matched_protocol_analysis"
    iv_dir = run_dir / "independent_verification"
    sa_dir.mkdir(parents=True, exist_ok=True)
    mp_dir.mkdir(parents=True, exist_ok=True)
    iv_dir.mkdir(parents=True, exist_ok=True)

    pooled_df = pd.DataFrame(pooled_raw_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    sb_df = pd.DataFrame(sb_raw_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    pooled_df.to_csv(sa_dir / "M08B2_OBSERVATION_POOLED_RAW_METRICS.csv", index=False)
    sb_df.to_csv(sa_dir / "M08B2_SERIES_BALANCED_RAW_METRICS.csv", index=False)
    pd.DataFrame(nn_rows).sort_values("nonneg_clean_mae_um").to_csv(sa_dir / "M08B2_NONNEGATIVE_METRICS.csv", index=False)
    pd.DataFrame(cond_rows).to_csv(sa_dir / "M08B2_CONDITION_LEVEL_METRICS.csv", index=False)
    pd.DataFrame(ser_rows).to_csv(sa_dir / "M08B2_SERIES_LEVEL_METRICS.csv", index=False)
    pd.DataFrame(ser_cond_rows).to_csv(sa_dir / "M08B2_SERIES_CONDITION_METRICS.csv", index=False)
    pd.DataFrame(worst_sc_rows).to_csv(sa_dir / "M08B2_WORST_SERIES_CONDITION_REGISTER.csv", index=False)
    pd.DataFrame(zw_pw_rows).to_csv(sa_dir / "M08B2_ZERO_POSITIVE_WIDTH_METRICS.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(sa_dir / "M08B2_ANALYTICAL_TOLERANCE_METRICS.csv", index=False)
    pd.DataFrame(sg_rows).to_csv(sa_dir / "M08B2_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(sa_dir / "M08B2_PREDICTION_CONSISTENCY_METRICS.csv", index=False)
    pd.DataFrame(partial_rows).to_csv(sa_dir / "M08B2_PARTIAL_PIPELINE_REGISTER.csv", index=False)

    t1_df = pooled_df.loc[pooled_df["pipeline_id"].isin(TRACK_I_SUBSET)].sort_values("raw_clean_mae_um").reset_index(drop=True)
    t2_df = pooled_df.loc[pooled_df["pipeline_id"].isin(TRACK_II_SUBSET)].sort_values("raw_mean_corrupted_mae_um").reset_index(drop=True)
    t1_df.to_csv(sa_dir / "M08B2_TRACK_I_SELECTED_LEADERBOARD.csv", index=False)
    t2_df.to_csv(sa_dir / "M08B2_TRACK_II_SELECTED_LEADERBOARD.csv", index=False)

    pd.DataFrame(m3_rows).to_csv(mp_dir / "M08B2_MATCHED_THREE_FOLD_COMPARISON.csv", index=False)
    pd.DataFrame(m5_rows).to_csv(mp_dir / "M08B2_MATCHED_FIVE_FOLD_COMPARISON.csv", index=False)
    pd.DataFrame(stab_rows).to_csv(mp_dir / "M08B2_MATCHED_PROTOCOL_PREDICTION_STABILITY.csv", index=False)
    pd.DataFrame(gap_rows).to_csv(mp_dir / "M08B2_GENERALIZATION_GAP_METRICS.csv", index=False)
    pd.DataFrame(rg_rows).to_csv(mp_dir / "M08B2_ROBUSTNESS_GENERALIZATION_DIFFERENCES.csv", index=False)

    # Extra Trees contrasts (E01, E05, E07, E10)
    pmap = pooled_df.set_index("pipeline_id").to_dict(orient="index")
    smap = sb_df.set_index("pipeline_id").to_dict(orient="index")
    et_rows = []
    if "ML01__RP00__AU00" in pmap:
        b, bs = pmap["ML01__RP00__AU00"], smap["ML01__RP00__AU00"]
        for ep in ("ML01__RP05__AU02", "ML01__RP05__AU04", "ML01__RP02__AU04"):
            if ep in pmap:
                et_rows.append({
                    "pipeline_id": ep, "role_id": pmap[ep]["role_id"],
                    "pooled_delta_clean_vs_e01": pmap[ep]["raw_clean_mae_um"] - b["raw_clean_mae_um"],
                    "pooled_delta_corr_vs_e01": pmap[ep]["raw_mean_corrupted_mae_um"] - b["raw_mean_corrupted_mae_um"],
                    "sb_delta_clean_vs_e01": smap[ep]["raw_clean_mae_um"] - bs["raw_clean_mae_um"],
                    "sb_delta_corr_vs_e01": smap[ep]["raw_mean_corrupted_mae_um"] - bs["raw_mean_corrupted_mae_um"],
                })
    pd.DataFrame(et_rows).to_csv(mp_dir / "M08B2_EXTRA_TREES_ENHANCEMENT_CONTRASTS.csv", index=False)

    # Pareto A, B, C (Observation-Pooled & Series-Balanced)
    pa = compute_exact_pareto(t1_df)
    pb = compute_exact_pareto(t2_df)
    pc = compute_exact_pareto(pooled_df)
    pa.to_csv(sa_dir / "M08B2_PARETO_FRONTIER_A.csv", index=False)
    pb.to_csv(sa_dir / "M08B2_PARETO_FRONTIER_B.csv", index=False)
    pc.to_csv(sa_dir / "M08B2_PARETO_FRONTIER_C.csv", index=False)

    sb_t1 = sb_df.loc[sb_df["pipeline_id"].isin(TRACK_I_SUBSET)].sort_values("raw_clean_mae_um").reset_index(drop=True)
    sb_t2 = sb_df.loc[sb_df["pipeline_id"].isin(TRACK_II_SUBSET)].sort_values("raw_mean_corrupted_mae_um").reset_index(drop=True)
    compute_exact_pareto(sb_t1).to_csv(sa_dir / "M08B2_SERIES_BALANCED_PARETO_FRONTIER_A.csv", index=False)
    compute_exact_pareto(sb_t2).to_csv(sa_dir / "M08B2_SERIES_BALANCED_PARETO_FRONTIER_B.csv", index=False)
    sb_pc = compute_exact_pareto(sb_df)
    sb_pc.to_csv(sa_dir / "M08B2_SERIES_BALANCED_PARETO_FRONTIER_C.csv", index=False)

    m3_df = pd.DataFrame(m3_rows).rename(columns={"clean_3f_um": "raw_clean_mae_um", "corrupted_3f_um": "raw_mean_corrupted_mae_um"})
    pc_3f_matched = compute_exact_pareto(m3_df)
    pc[["pipeline_id", "role_id", "is_pareto_efficient"]].merge(
        pc_3f_matched[["pipeline_id", "is_pareto_efficient"]], on="pipeline_id", suffixes=("_loso", "_3f_matched")
    ).to_csv(mp_dir / "M08B2_MATCHED_HISTORICAL_PARETO_COMPARISON.csv", index=False)

    cov = {
        "complete_pipelines": int(len(complete_pids)), "authorized_pipelines": 8,
        "partial_pipelines": int(len(partial_rows)), "total_verified_prediction_rows": int(total_verified_rows),
        "all_keys_unique": all_keys_ok, "all_manwidth_exact": all_man_ok, "all_nonneg_clip_exact": all_clip_ok,
    }
    (iv_dir / "M08B2_SCIENTIFIC_COVERAGE.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (iv_dir / "M08B2_INDEPENDENT_PREDICTION_VERIFICATION.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (iv_dir / "M08B2_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(
        json.dumps({
            "coverage": cov,
            "pooled_pareto_c": pc.loc[pc["is_pareto_efficient"], ["pipeline_id", "role_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
            "series_balanced_pareto_c": sb_pc.loc[sb_pc["is_pareto_efficient"], ["pipeline_id", "role_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
        }, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame([
        {"limitation_id": "LOSO-L01", "description": "Internal grouped LOSO evaluation across 4 Series on the same 19,098 observations; not external validation."},
        {"limitation_id": "LOSO-L02", "description": "Series sizes are unequal (2,292 to 7,026 rows); observation-pooled and Series-balanced metrics are reported separately."},
        {"limitation_id": "LOSO-L03", "description": "Protocol B vs LOSO gaps reflect combined Series shift, fitting size/composition, augmentation draws (80030), and optimizer exposure."},
        {"limitation_id": "LOSO-L04", "description": "Synthetic photometric corruptions are stress tests, not proven field imaging invariance."},
        {"limitation_id": "LOSO-L05", "description": "FM03 pretraining overlap remains UNKNOWN."},
    ]).to_csv(sa_dir / "M08B2_CONSOLIDATED_LIMITATIONS_REGISTER.csv", index=False)
    (sa_dir / "M08B2_INTEGRATED_SCIENTIFIC_REPORT.md").write_text(
        f"# M08B2 LOSO Scientific Report\n\n- **Complete Pipelines:** `{len(complete_pids)}/8`\n- **Total Verified Rows:** `{total_verified_rows:,}`\n",
        encoding="utf-8",
    )
    print(json.dumps(cov, indent=2))


if __name__ == "__main__":
    main()
