"""Run 28 (M08B1) Stage F: Independent Prediction Verification, Metrics, Matched 3v5 Sensitivity & Pareto."""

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
from src.evaluation.m08b1_gates import sha256_file

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
SPLIT_5FOLD_CSV = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv"
PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"
PARENT_M08AFR_ID = "M08AFR_20261202_150110_DESKTOP-CQB09OU"

TRACK_I_SUBSET = {"ML01__RP00__AU00", "ML02__RP00__AU00", "FM03__RP00__AU00", "SG06__RP00__AU00"}
TRACK_II_SUBSET = {
    "ML01__RP00__AU00", "ML01__RP05__AU03", "ML01__RP05__AU01", "HY03_SINGLE_RAW__RP00__AU04_UM01",
    "ML01__RP05__AU02", "ML01__RP05__AU04", "ML05__RP05__AU04", "ML01__RP02__AU04", "DL03__RP05__AU03",
}


def _norm_hist_df(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "condition" in out.columns and "condition_id" not in out.columns:
        out["condition_id"] = out["condition"].astype(str)
    if "y_true" in out.columns and "y_true_um" not in out.columns:
        out["y_true_um"] = out["y_true"].astype(np.float64)
    if "y_pred_raw" in out.columns and "y_pred_raw_um" not in out.columns:
        out["y_pred_raw_um"] = out["y_pred_raw"].astype(np.float64)
    if "y_pred_nonneg" in out.columns and "y_pred_nonnegative_um" not in out.columns:
        out["y_pred_nonnegative_um"] = out["y_pred_nonneg"].astype(np.float64)
    return out[["pipeline_id", "condition_id", "source_row_id", "y_true_um", "y_pred_raw_um", "y_pred_nonnegative_um"]]


def _load_3fold_matched(pid: str) -> pd.DataFrame:
    p_m08a = REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID / "predictions"
    p_m08ac = REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID / "published_predictions"
    p_m08afr = REPO_ROOT / "reports" / "runs" / PARENT_M08AFR_ID / "prediction_evidence"

    if pid in {"ML01__RP00__AU00", "ML02__RP00__AU00", "ML01__RP05__AU04", "ML05__RP05__AU04", "HY03_SINGLE_RAW__RP00__AU04_UM01"}:
        parts = [_norm_hist_df(pd.read_csv(p_m08a / f"{pid}__fold_{f}.csv.gz", float_precision="round_trip")) for f in (0, 1, 2)]
    elif pid in {"ML01__RP05__AU03", "ML01__RP05__AU01", "ML01__RP05__AU02", "DL03__RP05__AU03", "ML01__RP02__AU04"}:
        idx_df = pd.read_csv(REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID / "accepted_index" / "M08AC_ACCEPTED_EVIDENCE_INDEX.csv")
        paths = sorted(idx_df.loc[idx_df["pipeline_id"] == pid, "scored_predictions_csv"].tolist())
        parts = [_norm_hist_df(pd.read_csv(p, float_precision="round_trip")) for p in paths]
    elif pid == "SG06__RP00__AU00":
        parts = [
            _norm_hist_df(pd.read_csv(p_m08afr / "SG06-F0-SA__scored_predictions.csv.gz", float_precision="round_trip")),
            _norm_hist_df(pd.read_csv(p_m08a / "SG06__RP00__AU00__fold_1.csv.gz", float_precision="round_trip")),
            _norm_hist_df(pd.read_csv(p_m08a / "SG06__RP00__AU00__fold_2.csv.gz", float_precision="round_trip")),
        ]
    elif pid == "FM03__RP00__AU00":
        parts = [_norm_hist_df(pd.read_csv(p_m08afr / f"FM03-F{f}-FB__scored_predictions.csv.gz", float_precision="round_trip")) for f in (0, 1, 2)]
    else:
        raise ValueError(f"Unknown historical 3-fold source for {pid}")
    df = pd.concat(parts, ignore_index=True)
    assert len(df) == 17 * 19098, f"3-fold row mismatch for {pid}: {len(df)}"
    return df


def _width_range(val: float) -> str:
    if val == 0.0:
        return "0_zero"
    if val <= 50.0:
        return "1_(0,50]"
    if val <= 150.0:
        return "2_(50,150]"
    return "3_gt150"


def _export_execution_registers(run_dir: Path, att_df: pd.DataFrame) -> None:
    pl_dir = run_dir / "persistent_ledger"
    op_cols = ["slot_id", "pipeline_id", "model_id", "fold_id", "state", "non_fm03_fits_started", "non_fm03_fits_completed", "fm03_primary_ctx_started", "fm03_total_ctx_completed", "eval_conditions", "new_predictions"]
    att_df[op_cols].to_csv(pl_dir / "M08B1_OPERATION_COUNTS.csv", index=False)

    reconcil = {
        "attempts_registered": int(len(att_df)),
        "attempts_finalized": int((att_df["state"] == "FINALIZATION_VERIFIED").sum()),
        "non_fm03_fits_started": int(att_df["non_fm03_fits_started"].sum()),
        "non_fm03_fits_completed": int(att_df["non_fm03_fits_completed"].sum()),
        "fm03_primary_ctx_started": int(att_df["fm03_primary_ctx_started"].sum()),
        "fm03_total_ctx_completed": int(att_df["fm03_total_ctx_completed"].sum()),
        "eval_conditions_total": int(att_df["eval_conditions"].sum()),
        "new_predictions_total": int(att_df["new_predictions"].sum()),
        "cumulative_elapsed_sec": float(att_df["complete_elapsed_sec"].sum()),
        "cumulative_cap_sec": 57600.0,
    }
    (pl_dir / "M08B1_BUDGET_RECONCILIATION.json").write_text(json.dumps(reconcil, indent=2), encoding="utf-8")

    art_rows, fm_rows, proc_rows, probe_rows, disc_rows, g08_rows, gate_rows, tx_rows, imm_rows, res_rows, rej_rows, xwalk_rows = [], [], [], [], [], [], [], [], [], [], [], []
    for _, r in att_df.iterrows():
        sid = r["slot_id"]
        adir = run_dir / "attempts" / sid / "attempt_001"
        ps = json.loads((adir / "probe_summary.json").read_text(encoding="utf-8")) if (adir / "probe_summary.json").is_file() else {}
        g08 = json.loads((adir / "g08_verification.json").read_text(encoding="utf-8")) if (adir / "g08_verification.json").is_file() else {}
        re = json.loads((adir / "resource_evidence.json").read_text(encoding="utf-8")) if (adir / "resource_evidence.json").is_file() else {}
        xw = json.loads((adir / "g01_g16_crosswalk.json").read_text(encoding="utf-8")) if (adir / "g01_g16_crosswalk.json").is_file() else []
        xwalk_rows.extend(xw)

        if r["model_id"] == "FM03":
            fm_rows.append({"slot_id": sid, "fold_id": r["fold_id"], "context_constructions": ps.get("context_constructions"), "context_b_kept_alive": ps.get("context_b_kept_alive"), "checkpoint_sha256": ps.get("checkpoint_sha256")})
        else:
            art_rows.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "artifact_path": ps.get("artifact_path"), "artifact_sha256": ps.get("artifact_sha256"), "actual_epochs": ps.get("actual_epochs"), "param_count": ps.get("param_count")})

        proc_rows.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "device": ps.get("device"), "actual_epochs": ps.get("actual_epochs"), "param_count": ps.get("param_count")})
        for cmp in g08.get("comparisons", []):
            disc_rows.append({"slot_id": sid, "model_id": r["model_id"], **cmp})
        probe_rows.append({"slot_id": sid, "model_id": r["model_id"], "passed": g08.get("passed"), "n_comparisons": len(g08.get("comparisons", []))})
        g08_rows.append({"slot_id": sid, "model_id": r["model_id"], "passed": g08.get("passed"), "tolerance_um": g08.get("tolerance_um")})
        gate_rows.append({"slot_id": sid, "state": r["state"], "g01_g16_passed": all(g.get("passed") for g in xw) if xw else False})
        tx_rows.append({"slot_id": sid, "accepted": r["accepted"], "published": r["published"], "finalized": r["finalized"], "transaction_sha256": r["transaction_sha256"]})
        imm_rows.append({"slot_id": sid, "precommit_sha": r["precommit_gate_sha256"], "tx_sha": r["transaction_sha256"], "postcommit_sha": r["postcommit_sha256"], "pub_sha": r["publication_sha256"], "acc_sha": r["accounting_sha256"]})
        res_rows.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "complete_elapsed_sec": r["complete_elapsed_sec"], "peak_cuda_alloc_mb": re.get("peak_cuda_alloc_mb"), "peak_vram_delta_mib": re.get("peak_vram_delta_mib")})
        if r["state"] != "FINALIZATION_VERIFIED":
            rej_rows.append({"slot_id": sid, "pipeline_id": r["pipeline_id"], "fold_id": r["fold_id"], "state": r["state"]})

    pd.DataFrame(art_rows).to_csv(pl_dir / "M08B1_FITTED_ARTIFACT_REGISTER.csv", index=False)
    pd.DataFrame(fm_rows).to_csv(pl_dir / "M08B1_FM03_CONTEXT_CONSTRUCTION_REGISTER.csv", index=False)
    pd.DataFrame(proc_rows).to_csv(pl_dir / "M08B1_EFFECTIVE_PROCEDURE_REGISTER.csv", index=False)
    pd.DataFrame(probe_rows).to_csv(pl_dir / "M08B1_NUMERICAL_PROBE_REGISTER.csv", index=False)
    pd.DataFrame(disc_rows).to_csv(pl_dir / "M08B1_NUMERICAL_DISCREPANCY_METRICS.csv", index=False)
    pd.DataFrame(g08_rows).to_csv(pl_dir / "M08B1_G08_READINESS_REGISTER.csv", index=False)
    pd.DataFrame(gate_rows).to_csv(pl_dir / "M08B1_ACCEPTANCE_GATE_REGISTER.csv", index=False)
    pd.DataFrame(tx_rows).to_csv(pl_dir / "M08B1_ACCEPTANCE_TRANSACTION_REGISTER.csv", index=False)
    pd.DataFrame(imm_rows).to_csv(pl_dir / "M08B1_IMMUTABLE_EVIDENCE_VERIFICATION.csv", index=False)
    pd.DataFrame(res_rows).to_csv(run_dir / "resource_evidence" / "M08B1_RESOURCE_USAGE.csv", index=False)
    pd.DataFrame(rej_rows).to_csv(run_dir / "rejected_evidence" / "M08B1_REJECTED_EVIDENCE_REGISTER.csv", index=False)
    pd.DataFrame(xwalk_rows).to_csv(pl_dir / "M08B1_G01_G16_CROSSWALK.csv", index=False)


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").read_text(encoding="utf-8").strip())
    allowlist = json.loads((run_dir / "authorization" / "M08B1_PIPELINE_AUTHORIZATION_ALLOWLIST.json").read_text(encoding="utf-8"))

    db_uri = f"file:{(run_dir / 'persistent_ledger' / 'm08b1_scientific_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    conn.close()
    _export_execution_registers(run_dir, att_df)

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    split_df = pd.read_csv(SPLIT_5FOLD_CSV)[["source_row_id", "image_group"]]
    meta_map = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "MANwidth"]].merge(split_df, on="source_row_id", how="left")
    meta_map["width_range"] = meta_map["MANwidth"].map(_width_range)

    # Independent prediction-level verification
    acc_df = att_df.loc[(att_df["accepted"] == 1) & (att_df["state"] == "FINALIZATION_VERIFIED")].copy()
    complete_pids, partial_rows = [], []
    raw_rows, nn_rows, cond_rows, fold_rows, zw_pw_rows, tol_rows, sg_rows, cons_rows = [], [], [], [], [], [], [], []
    hist_3f_rows, sens_rows, cond_sens_rows, stab_rows = [], [], [], []

    total_verified_rows = 0
    all_keys_ok = True
    all_man_ok = True
    all_clip_ok = True

    for pid in sorted(allowlist["pipelines"].keys()):
        p_att = acc_df.loc[acc_df["pipeline_id"] == pid].sort_values("fold_id")
        if len(p_att) < 5:
            partial_rows.append({"pipeline_id": pid, "accepted_folds": int(len(p_att)), "status": "PARTIAL_NOT_COMPLETE"})
            continue

        dfs = [pd.read_csv(run_dir / "predictions" / f"{r['slot_id']}__scored_predictions.csv.gz", float_precision="round_trip") for _, r in p_att.iterrows()]
        pdf = pd.concat(dfs, ignore_index=True)
        total_verified_rows += len(pdf)
        if len(pdf) != 17 * 19098 or pdf.duplicated(subset=["pipeline_id", "fold_id", "condition_id", "source_row_id"]).any():
            all_keys_ok = False
            partial_rows.append({"pipeline_id": pid, "accepted_folds": int(len(p_att)), "status": "KEY_OR_ROW_ERROR"})
            continue

        pdf = pdf.merge(meta_map[["source_row_id", "image_group", "MANwidth", "width_range"]], on="source_row_id", how="left")
        if not np.array_equal(pdf["y_true_um"].to_numpy(dtype=np.float64), pdf["MANwidth"].to_numpy(dtype=np.float64)):
            all_man_ok = False
        if not np.array_equal(pdf["y_pred_nonnegative_um"].to_numpy(dtype=np.float64), np.maximum(0.0, pdf["y_pred_raw_um"].to_numpy(dtype=np.float64))):
            all_clip_ok = False

        complete_pids.append(pid)
        role_id = allowlist["pipelines"][pid]["role_id"]

        # Fold-level metrics
        for fid, fgrp in pdf.groupby("fold_id", sort=True):
            c_sub = fgrp.loc[fgrp["condition_id"] == "CLEAN"]
            cm = _policy_metrics(c_sub["y_true_um"].to_numpy(dtype=np.float64), c_sub["y_pred_raw_um"].to_numpy(dtype=np.float64))
            corr_maes = {
                cid: _policy_metrics(cgrp["y_true_um"].to_numpy(dtype=np.float64), cgrp["y_pred_raw_um"].to_numpy(dtype=np.float64))["mae_um"]
                for cid, cgrp in fgrp.groupby("condition_id") if cid != "CLEAN"
            }
            worst_c = max(corr_maes, key=lambda k: corr_maes[k])
            fold_rows.append({"pipeline_id": pid, "role_id": role_id, "fold_id": int(fid), "n_held_out": int(len(c_sub)), "raw_clean_mae_um": cm["mae_um"], "raw_clean_rmse_um": cm["rmse_um"], "raw_clean_ccc": cm["ccc"], "raw_mean_corrupted_mae_um": float(np.mean(list(corr_maes.values()))), "raw_worst_mae_um": corr_maes[worst_c], "raw_worst_cond": worst_c})

        # Condition-level pooled metrics (RAW & NONNEGATIVE)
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
            zw = yt == 0.0
            pw = yt > 0.0
            for pol, yp in (("RAW", yp_r), ("NONNEGATIVE", yp_n)):
                zw_pw_rows.append({
                    "pipeline_id": pid, "condition_id": cid, "prediction_policy": pol,
                    "zw_mae_um": float(np.mean(np.abs(yp[zw] - yt[zw]))), "zw_above_5um_rate": float(np.mean(yp[zw] > 5.0)),
                    "pw_mae_um": float(np.mean(np.abs(yp[pw] - yt[pw]))), "pw_ccc": _ccc(yt[pw], yp[pw]),
                })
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

        raw_entry = {
            "pipeline_id": pid, "role_id": role_id,
            "raw_clean_mae_um": raw_c_maes["CLEAN"], "raw_clean_rmse_um": rc_m["rmse_um"], "raw_clean_ccc": rc_m["ccc"],
            "raw_mean_corrupted_mae_um": float(np.mean([raw_c_maes[c] for c in corr_conds])),
            "raw_worst_condition_mae_um": raw_c_maes[rw_c], "raw_worst_condition_id": rw_c,
            "neg_pred_rate_clean": float(np.mean(clean_idx["y_pred_raw_um"].to_numpy(dtype=np.float64) < 0.0)),
        }
        raw_rows.append(raw_entry)
        nn_rows.append({
            "pipeline_id": pid, "role_id": role_id,
            "nonneg_clean_mae_um": nn_c_maes["CLEAN"], "nonneg_clean_rmse_um": nc_m["rmse_um"], "nonneg_clean_ccc": nc_m["ccc"],
            "nonneg_mean_corrupted_mae_um": float(np.mean([nn_c_maes[c] for c in corr_conds])),
            "nonneg_worst_condition_mae_um": nn_c_maes[nw_c], "nonneg_worst_condition_id": nw_c,
        })

        # Matched 3-fold vs 5-fold join on (pipeline_id, condition_id, source_row_id)
        h3 = _load_3fold_matched(pid)
        joined = pdf[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]].merge(
            h3[["condition_id", "source_row_id", "y_true_um", "y_pred_raw_um"]],
            on=["condition_id", "source_row_id"],
            suffixes=("_5f", "_3f"),
        )
        assert len(joined) == 17 * 19098
        assert np.array_equal(joined["y_true_um_5f"].to_numpy(dtype=np.float64), joined["y_true_um_3f"].to_numpy(dtype=np.float64))

        h3_maes = {}
        for cid, jgrp in joined.groupby("condition_id", sort=True):
            yt = jgrp["y_true_um_3f"].to_numpy(dtype=np.float64)
            p3 = jgrp["y_pred_raw_um_3f"].to_numpy(dtype=np.float64)
            p5 = jgrp["y_pred_raw_um_5f"].to_numpy(dtype=np.float64)
            m3 = float(np.mean(np.abs(p3 - yt)))
            m5 = float(np.mean(np.abs(p5 - yt)))
            h3_maes[cid] = m3
            pdiff = p5 - p3
            adiff = np.abs(pdiff)
            cond_sens_rows.append({"pipeline_id": pid, "condition_id": cid, "mae_3f_um": m3, "mae_5f_um": m5, "delta_mae_um": m5 - m3})
            stab_rows.append({"pipeline_id": pid, "condition_id": cid, "mean_abs_pred_diff_um": float(np.mean(adiff)), "median_abs_pred_diff_um": float(np.median(adiff)), "p95_abs_pred_diff_um": float(np.percentile(adiff, 95)), "pred_rmse_um": float(np.sqrt(np.mean(pdiff ** 2)))})

        h3_corr = [h3_maes[c] for c in corr_conds]
        h3_clean = h3_maes["CLEAN"]
        h3_mcorr = float(np.mean(h3_corr))
        h3_worst = float(max(h3_corr))
        hist_3f_rows.append({"pipeline_id": pid, "role_id": role_id, "raw_clean_mae_um": h3_clean, "raw_mean_corrupted_mae_um": h3_mcorr, "raw_worst_condition_mae_um": h3_worst})
        sens_rows.append({
            "pipeline_id": pid, "role_id": role_id,
            "clean_3f_um": h3_clean, "clean_5f_um": raw_entry["raw_clean_mae_um"], "delta_clean_mae_um": raw_entry["raw_clean_mae_um"] - h3_clean,
            "corrupted_3f_um": h3_mcorr, "corrupted_5f_um": raw_entry["raw_mean_corrupted_mae_um"], "delta_corrupted_mae_um": raw_entry["raw_mean_corrupted_mae_um"] - h3_mcorr,
            "worst_3f_um": h3_worst, "worst_5f_um": raw_entry["raw_worst_condition_mae_um"], "delta_worst_mae_um": raw_entry["raw_worst_condition_mae_um"] - h3_worst,
        })

    sa_dir = run_dir / "scientific_analysis"
    se_dir = run_dir / "sensitivity_analysis"
    iv_dir = run_dir / "independent_verification"
    sa_dir.mkdir(parents=True, exist_ok=True)
    se_dir.mkdir(parents=True, exist_ok=True)
    iv_dir.mkdir(parents=True, exist_ok=True)

    raw_df_out = pd.DataFrame(raw_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    nn_df_out = pd.DataFrame(nn_rows).sort_values("nonneg_clean_mae_um").reset_index(drop=True)
    raw_df_out.to_csv(sa_dir / "M08B1_COMPLETE_RAW_METRICS.csv", index=False)
    nn_df_out.to_csv(sa_dir / "M08B1_NONNEGATIVE_METRICS.csv", index=False)
    pd.DataFrame(cond_rows).to_csv(sa_dir / "M08B1_CONDITION_LEVEL_METRICS.csv", index=False)
    pd.DataFrame(fold_rows).to_csv(sa_dir / "M08B1_FOLD_LEVEL_METRICS.csv", index=False)
    pd.DataFrame(zw_pw_rows).to_csv(sa_dir / "M08B1_ZERO_POSITIVE_WIDTH_METRICS.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(sa_dir / "M08B1_ANALYTICAL_TOLERANCE_METRICS.csv", index=False)
    pd.DataFrame(sg_rows).to_csv(sa_dir / "M08B1_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(sa_dir / "M08B1_PREDICTION_CONSISTENCY_METRICS.csv", index=False)
    pd.DataFrame(partial_rows).to_csv(sa_dir / "M08B1_PARTIAL_PIPELINE_REGISTER.csv", index=False)

    t1_5f = raw_df_out.loc[raw_df_out["pipeline_id"].isin(TRACK_I_SUBSET)].sort_values("raw_clean_mae_um").reset_index(drop=True)
    t2_5f = raw_df_out.loc[raw_df_out["pipeline_id"].isin(TRACK_II_SUBSET)].sort_values("raw_mean_corrupted_mae_um").reset_index(drop=True)
    t1_5f.to_csv(sa_dir / "M08B1_TRACK_I_SELECTED_LEADERBOARD.csv", index=False)
    t2_5f.to_csv(sa_dir / "M08B1_TRACK_II_SELECTED_LEADERBOARD.csv", index=False)

    hist_3f_df = pd.DataFrame(hist_3f_rows)
    sens_df = pd.DataFrame(sens_rows)
    hist_3f_df.to_csv(se_dir / "M08B1_HISTORICAL_MATCHED_THREE_FOLD_METRICS.csv", index=False)
    sens_df.to_csv(se_dir / "M08B1_MATCHED_PROTOCOL_COMPARISON.csv", index=False)
    pd.DataFrame(cond_sens_rows).to_csv(se_dir / "M08B1_MATCHED_CONDITION_SENSITIVITY.csv", index=False)
    pd.DataFrame(stab_rows).to_csv(se_dir / "M08B1_MATCHED_PREDICTION_STABILITY.csv", index=False)

    # Extra Trees matched enhancement comparison vs E01/B01
    et_pids = ["ML01__RP05__AU03", "ML01__RP05__AU01", "ML01__RP05__AU02", "ML01__RP05__AU04", "ML01__RP02__AU04"]
    smap = sens_df.set_index("pipeline_id").to_dict(orient="index")
    et_rows = []
    if "ML01__RP00__AU00" in smap:
        b = smap["ML01__RP00__AU00"]
        for ep in et_pids:
            if ep in smap:
                t = smap[ep]
                et_rows.append({
                    "pipeline_id": ep, "role_id": t["role_id"],
                    "delta_clean_vs_e01_3f": t["clean_3f_um"] - b["clean_3f_um"],
                    "delta_corr_vs_e01_3f": t["corrupted_3f_um"] - b["corrupted_3f_um"],
                    "delta_clean_vs_e01_5f": t["clean_5f_um"] - b["clean_5f_um"],
                    "delta_corr_vs_e01_5f": t["corrupted_5f_um"] - b["corrupted_5f_um"],
                })
    pd.DataFrame(et_rows).to_csv(se_dir / "M08B1_MATCHED_EXTRA_TREES_ENHANCEMENT_COMPARISON.csv", index=False)

    # Pareto A5, B5, C5 & Matched 3-fold Pareto
    pa5 = compute_exact_pareto(t1_5f)
    pb5 = compute_exact_pareto(t2_5f)
    pc5 = compute_exact_pareto(raw_df_out)
    pc3_matched = compute_exact_pareto(hist_3f_df)
    pa5.to_csv(se_dir / "M08B1_PARETO_FRONTIER_A5.csv", index=False)
    pb5.to_csv(se_dir / "M08B1_PARETO_FRONTIER_B5.csv", index=False)
    pc5.to_csv(se_dir / "M08B1_PARETO_FRONTIER_C5.csv", index=False)
    pc3_matched.to_csv(se_dir / "M08B1_MATCHED_HISTORICAL_PARETO_FRONTIERS.csv", index=False)

    pmov = pc5[["pipeline_id", "role_id", "is_pareto_efficient"]].merge(
        pc3_matched[["pipeline_id", "is_pareto_efficient"]], on="pipeline_id", suffixes=("_5f", "_3f_matched")
    )
    pmov.to_csv(se_dir / "M08B1_PARETO_MEMBERSHIP_SENSITIVITY.csv", index=False)

    cov = {
        "complete_pipelines": int(len(complete_pids)),
        "authorized_pipelines": 12,
        "partial_pipelines": int(len(partial_rows)),
        "total_verified_prediction_rows": int(total_verified_rows),
        "all_keys_unique": all_keys_ok,
        "all_manwidth_exact": all_man_ok,
        "all_nonneg_clip_exact": all_clip_ok,
    }
    (iv_dir / "M08B1_SCIENTIFIC_COVERAGE.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (iv_dir / "M08B1_INDEPENDENT_PREDICTION_VERIFICATION.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
    (iv_dir / "M08B1_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(
        json.dumps(
            {
                "coverage": cov,
                "pareto_c5_winners": pc5.loc[pc5["is_pareto_efficient"], ["pipeline_id", "role_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
                "pareto_c3_matched_winners": pc3_matched.loc[pc3_matched["is_pareto_efficient"], ["pipeline_id", "role_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_dict(orient="records"),
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    pd.DataFrame([
        {"limitation_id": "M08B1-L01", "description": "Grouped internal 5-fold sensitivity on the same 19,098 observations; not external validation."},
        {"limitation_id": "M08B1-L02", "description": "3-fold vs 5-fold differences reflect combined split membership, fitting size, fresh AU01-AU04 draws, and neural optimizer exposure."},
        {"limitation_id": "M08B1-L03", "description": "Synthetic corruption profiles are stress tests, not proven field imaging invariance."},
        {"limitation_id": "M08B1-L04", "description": "E08, E09, and E06 lack new 5-fold clean-trained raw anchors in the 12-pipeline roster."},
        {"limitation_id": "M08B1-L05", "description": "FM03 pretraining overlap with public crack benchmarks remains UNKNOWN."},
    ]).to_csv(sa_dir / "M08B1_CONSOLIDATED_LIMITATIONS_REGISTER.csv", index=False)

    (sa_dir / "M08B1_SCIENTIFIC_REPORT.md").write_text(
        f"# M08B1 Five-Fold Grouped Sensitivity Scientific Report\n\n- **Complete Pipelines:** `{len(complete_pids)}/12`\n- **Total Verified Rows:** `{total_verified_rows:,}`\n- **Pareto C5 Winners:** `{', '.join(pc5.loc[pc5['is_pareto_efficient'], 'pipeline_id'].tolist())}`\n",
        encoding="utf-8",
    )
    (se_dir / "M08B1_SENSITIVITY_INTERPRETATION.md").write_text(
        "# M08B1 Matched 3-Fold vs 5-Fold Sensitivity Interpretation\n\nSee `M08B1_MATCHED_PROTOCOL_COMPARISON.csv` and `M08B1_PARETO_MEMBERSHIP_SENSITIVITY.csv` for full paired comparisons.\n",
        encoding="utf-8",
    )
    print(json.dumps(cov, indent=2))


if __name__ == "__main__":
    main()
