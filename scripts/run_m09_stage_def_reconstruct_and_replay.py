"""Run 34 (M09) Stages D, E, F:
Tests, exact final descriptive sensitivity corrections, full prediction-level numerical reconstruction
(Protocol B 22, 5-fold 10+FM03, LOSO 8, Stored Refs 2), and saved-draw statistical replay.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m09_analysis import (
    compute_pareto_efficient,
    lins_ccc,
    load_and_verify_predictions,
    replay_saved_draws,
)

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RUN33_DIR = REPO_ROOT / "reports" / "runs" / "M08C_20261204_121442_DESKTOP-CQB09OU"
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").read_text(encoding="utf-8").strip())

CONDITIONS_17 = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]
COND_SET = set(CONDITIONS_17)
CORR_CONDS = [c for c in CONDITIONS_17 if c != "CLEAN"]


def run_tests() -> None:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "-v", "tests/test_m09_consolidated_analysis.py"],
        cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    )
    (RUN_DIR / "execution_records" / "M09_ANALYSIS_TEST_LOG.txt").write_text(res.stdout + "\n" + res.stderr, encoding="utf-8")


def summarize_pipeline(df: pd.DataFrame, man_series: pd.Series, zw_mask_map: pd.Series) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Compute primary raw, nonnegative, zero/positive-width, and tolerance metrics from full 17-cond df."""
    cond_rows = []
    for cond, g in df.groupby("condition_id"):
        yt = g["y_true_um"].to_numpy(dtype=np.float64)
        yr = g["y_pred_raw_um"].to_numpy(dtype=np.float64)
        yn = g["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        zw = zw_mask_map.loc[g["source_row_id"].to_numpy()].to_numpy()
        ae_r = np.abs(yr - yt)
        ae_n = np.abs(yn - yt)
        cond_rows.append({
            "condition_id": cond,
            "raw_mae_um": float(ae_r.mean()),
            "raw_rmse_um": float(np.sqrt(np.mean((yr - yt) ** 2))),
            "raw_ccc": lins_ccc(yt, yr),
            "raw_bias_um": float((yr - yt).mean()),
            "raw_zw_mae_um": float(ae_r[zw].mean()),
            "raw_pw_mae_um": float(ae_r[~zw].mean()),
            "nonneg_mae_um": float(ae_n.mean()),
            "nonneg_rmse_um": float(np.sqrt(np.mean((yn - yt) ** 2))),
            "nonneg_zw_mae_um": float(ae_n[zw].mean()),
            "tol_5um": float((ae_r <= 5.0).mean()),
            "tol_10um": float((ae_r <= 10.0).mean()),
            "tol_20um": float((ae_r <= 20.0).mean()),
            "tol_50um": float((ae_r <= 50.0).mean()),
            "neg_rate": float((yr < 0).mean()),
        })
    cdf = pd.DataFrame(cond_rows).set_index("condition_id")
    clean = cdf.loc["CLEAN"]
    corr = cdf.loc[CORR_CONDS]
    worst_id = str(corr["raw_mae_um"].idxmax())
    summary = {
        "raw_clean_mae_um": float(clean["raw_mae_um"]),
        "raw_clean_rmse_um": float(clean["raw_rmse_um"]),
        "raw_clean_ccc": float(clean["raw_ccc"]),
        "raw_clean_bias_um": float(clean["raw_bias_um"]),
        "raw_mean_corrupted_mae_um": float(corr["raw_mae_um"].mean()),
        "raw_worst_condition_mae_um": float(corr["raw_mae_um"].max()),
        "raw_worst_condition_id": worst_id,
        "raw_zw_clean_mae_um": float(clean["raw_zw_mae_um"]),
        "raw_zw_mean_corrupted_mae_um": float(corr["raw_zw_mae_um"].mean()),
        "raw_pw_clean_mae_um": float(clean["raw_pw_mae_um"]),
        "raw_pw_mean_corrupted_mae_um": float(corr["raw_pw_mae_um"].mean()),
        "nonneg_clean_mae_um": float(clean["nonneg_mae_um"]),
        "nonneg_mean_corrupted_mae_um": float(corr["nonneg_mae_um"].mean()),
        "nonneg_worst_condition_mae_um": float(corr["nonneg_mae_um"].max()),
        "clean_tol_5um": float(clean["tol_5um"]),
        "clean_tol_10um": float(clean["tol_10um"]),
        "clean_tol_20um": float(clean["tol_20um"]),
        "clean_tol_50um": float(clean["tol_50um"]),
        "corr_mean_tol_10um": float(corr["tol_10um"].mean()),
        "clean_neg_rate": float(clean["neg_rate"]),
    }
    return summary, cond_rows


def main() -> None:
    t0 = time.monotonic()
    run_tests()

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    man_series = raw_df.set_index("source_row_id")["MANwidth"].astype(np.float64)
    zw_mask_map = (man_series == 0.0)
    series_map = raw_df.set_index("source_row_id")["Series"]
    series_names = sorted(raw_df["Series"].unique().tolist())

    # Dataset summary
    cdir = RUN_DIR / "consolidated_analysis"
    pd.DataFrame([
        {"Series": s, "n_obs": int((raw_df["Series"] == s).sum()), "n_images": int(raw_df.loc[raw_df["Series"] == s, "Image"].nunique()),
         "n_gridlines": int(raw_df.loc[raw_df["Series"] == s].groupby(["Image", "Gridline"]).ngroups),
         "n_zw": int(((raw_df["Series"] == s) & (raw_df["MANwidth"] == 0)).sum()),
         "n_pw": int(((raw_df["Series"] == s) & (raw_df["MANwidth"] > 0)).sum()),
         "man_mean_um": float(raw_df.loc[raw_df["Series"] == s, "MANwidth"].mean()),
         "man_max_um": float(raw_df.loc[raw_df["Series"] == s, "MANwidth"].max())}
        for s in series_names
    ]).to_csv(cdir / "M09_FINAL_DATASET_SUMMARY.csv", index=False)

    # Historical stored reference results
    ref_rows = []
    for ref_id, col in [("RF03_STORED_AEDWIDTH", "AEDwidth"), ("RF04_STORED_DLMWIDTH", "DLMwidth")]:
        yt = raw_df["MANwidth"].to_numpy(dtype=np.float64)
        yp = raw_df[col].to_numpy(dtype=np.float64)
        ae = np.abs(yp - yt)
        zw = yt == 0
        ref_rows.append({
            "reference_id": ref_id, "n_obs": len(yt), "raw_clean_mae_um": float(ae.mean()),
            "raw_clean_rmse_um": float(np.sqrt(np.mean((yp - yt) ** 2))), "raw_clean_ccc": lins_ccc(yt, yp),
            "raw_clean_bias_um": float((yp - yt).mean()), "raw_zw_clean_mae_um": float(ae[zw].mean()),
            "raw_pw_clean_mae_um": float(ae[~zw].mean()), "tol_10um": float((ae <= 10.0).mean()),
            "tol_20um": float((ae <= 20.0).mean()), "tol_50um": float((ae <= 50.0).mean()),
        })
    pd.DataFrame(ref_rows).to_csv(cdir / "M09_FINAL_HISTORICAL_REFERENCE_RESULTS.csv", index=False)

    allow = pd.read_csv(RUN_DIR / "evidence_registers" / "M09_MASTER_ACCEPTED_PREDICTION_ALLOWLIST.csv")
    app22 = pd.read_csv(RUN33_DIR / "evidence_identity" / "M08C_APPROVED_AI_DEFINITION_REGISTER.csv").set_index("pipeline_id")

    # 1. Reconstruct Primary Protocol B (22 pipelines)
    pb_allow = allow[allow["protocol"] == "Protocol_B_3Fold"]
    pb_summary_rows, pb_cond_rows = [], []
    pb_clean_cache: dict[str, pd.Series] = {}
    for pid, grp in pb_allow.groupby("pipeline_id"):
        files = [REPO_ROOT / p for p in grp.sort_values("fold")["file_path"]]
        df_p = load_and_verify_predictions(files, man_series, COND_SET, expected_rows_total=17 * 19098)
        summ, crows = summarize_pipeline(df_p, man_series, zw_mask_map)
        role = str(app22.loc[pid, "approved_role"])
        pb_summary_rows.append({"pipeline_id": pid, "approved_role": role, **summ})
        for cr in crows:
            pb_cond_rows.append({"pipeline_id": pid, "approved_role": role, **cr})
        if pid in {"FM03__RP00__AU00", "ML01__RP00__AU00"}:
            c_df = df_p[df_p["condition_id"] == "CLEAN"].set_index("source_row_id")["y_pred_raw_um"]
            pb_clean_cache[pid] = c_df

    pb_df = pd.DataFrame(pb_summary_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    pb_df["is_pareto_c_integrated"] = compute_pareto_efficient(pb_df, "raw_clean_mae_um", "raw_mean_corrupted_mae_um")
    pb_df.to_csv(cdir / "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", index=False)
    pd.DataFrame(pb_cond_rows).to_csv(cdir / "M09_FINAL_PRIMARY_CONDITION_METRICS.csv", index=False)
    pb_df[["pipeline_id", "approved_role", "raw_clean_mae_um", "nonneg_clean_mae_um", "raw_mean_corrupted_mae_um", "nonneg_mean_corrupted_mae_um", "clean_neg_rate"]].to_csv(
        cdir / "M09_FINAL_PRIMARY_RAW_NONNEGATIVE_COMPARISON.csv", index=False
    )
    pb_df[["pipeline_id", "approved_role", "raw_zw_clean_mae_um", "raw_zw_mean_corrupted_mae_um", "raw_pw_clean_mae_um", "raw_pw_mean_corrupted_mae_um"]].to_csv(
        cdir / "M09_FINAL_ZERO_POSITIVE_WIDTH_RESULTS.csv", index=False
    )
    pb_df[["pipeline_id", "approved_role", "clean_tol_5um", "clean_tol_10um", "clean_tol_20um", "clean_tol_50um", "corr_mean_tol_10um"]].to_csv(
        cdir / "M09_FINAL_ANALYTICAL_TOLERANCE_RESULTS.csv", index=False
    )

    # 2. Reconstruct 5-Fold (10 complete + FM03 4/5 partial) + exact FM03 vs E01 common support
    f5_allow = allow[allow["protocol"] == "Protocol_B5_5Fold"]
    f5_rows = []
    f5_clean_cache: dict[str, pd.Series] = {}
    for pid, grp in f5_allow.groupby("pipeline_id"):
        files = [REPO_ROOT / p for p in grp.sort_values("fold")["file_path"]]
        exp_n = None if pid == "FM03__RP00__AU00" else 17 * 19098
        df_p = load_and_verify_predictions(files, man_series, COND_SET, expected_rows_total=exp_n)
        summ, _ = summarize_pipeline(df_p, man_series, zw_mask_map)
        f5_rows.append({"pipeline_id": pid, "n_folds": len(files), "n_obs": len(df_p) // 17, "is_complete": len(files) == 5, **summ})
        if pid in {"FM03__RP00__AU00", "ML01__RP00__AU00"}:
            f5_clean_cache[pid] = df_p[df_p["condition_id"] == "CLEAN"].set_index("source_row_id")["y_pred_raw_um"]
    f5_df = pd.DataFrame(f5_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    f5_df.to_csv(cdir / "M09_FINAL_FIVE_FOLD_RESULTS.csv", index=False)

    # Exact Stage D 5-fold FM03 vs E01 common support (15,264 rows) & primary restricted C6
    sdir = RUN_DIR / "final_sensitivity"
    cs_sids = np.sort(f5_clean_cache["FM03__RP00__AU00"].index.to_numpy(dtype=np.int64))
    assert len(cs_sids) == 15264
    yt_cs = man_series.loc[cs_sids].to_numpy()
    f5_fm03_mae = float(np.abs(f5_clean_cache["FM03__RP00__AU00"].loc[cs_sids].to_numpy() - yt_cs).mean())
    f5_e01_mae = float(np.abs(f5_clean_cache["ML01__RP00__AU00"].loc[cs_sids].to_numpy() - yt_cs).mean())
    pd.DataFrame([{
        "protocol": "Protocol_B5_5Fold_Partial_Support", "n_obs": len(cs_sids), "excluded_obs": 19098 - len(cs_sids),
        "n_zw": int(zw_mask_map.loc[cs_sids].sum()), "fm03_clean_mae_um": f5_fm03_mae, "e01_clean_mae_um": f5_e01_mae,
        "c6_delta_fm03_minus_e01_um": f5_fm03_mae - f5_e01_mae,
    }]).to_csv(sdir / "M09_FIVE_FOLD_FM03_E01_COMMON_SUPPORT.csv", index=False)

    p3_fm03_mae = float(np.abs(pb_clean_cache["FM03__RP00__AU00"].loc[cs_sids].to_numpy() - yt_cs).mean())
    p3_e01_mae = float(np.abs(pb_clean_cache["ML01__RP00__AU00"].loc[cs_sids].to_numpy() - yt_cs).mean())
    pd.DataFrame([
        {"scope": "Primary_3Fold_Full_19098", "n_obs": 19098, "fm03_clean_mae_um": float(pb_df.loc[pb_df["pipeline_id"] == "FM03__RP00__AU00", "raw_clean_mae_um"].iloc[0]),
         "e01_clean_mae_um": float(pb_df.loc[pb_df["pipeline_id"] == "ML01__RP00__AU00", "raw_clean_mae_um"].iloc[0]),
         "c6_delta_um": float(pb_df.loc[pb_df["pipeline_id"] == "FM03__RP00__AU00", "raw_clean_mae_um"].iloc[0] - pb_df.loc[pb_df["pipeline_id"] == "ML01__RP00__AU00", "raw_clean_mae_um"].iloc[0])},
        {"scope": "Primary_3Fold_Restricted_15264", "n_obs": len(cs_sids), "fm03_clean_mae_um": p3_fm03_mae, "e01_clean_mae_um": p3_e01_mae, "c6_delta_um": p3_fm03_mae - p3_e01_mae},
        {"scope": "Five_Fold_Partial_15264", "n_obs": len(cs_sids), "fm03_clean_mae_um": f5_fm03_mae, "e01_clean_mae_um": f5_e01_mae, "c6_delta_um": f5_fm03_mae - f5_e01_mae},
    ]).to_csv(sdir / "M09_PRIMARY_C6_RESTRICTED_COMMON_SUPPORT.csv", index=False)

    # 3. Reconstruct LOSO (8 complete) + Stage D LOSO per-Series all 7 endpoints & Series-balanced C5
    loso_allow = allow[allow["protocol"] == "Protocol_C_LOSO"]
    loso_rows = []
    loso_dfs: dict[str, pd.DataFrame] = {}
    for pid, grp in loso_allow.groupby("pipeline_id"):
        files = [REPO_ROOT / p for p in grp.sort_values("fold")["file_path"]]
        df_p = load_and_verify_predictions(files, man_series, COND_SET, expected_rows_total=17 * 19098)
        df_p["Series"] = series_map.loc[df_p["source_row_id"].to_numpy()].to_numpy()
        df_p["is_zw"] = zw_mask_map.loc[df_p["source_row_id"].to_numpy()].to_numpy()
        df_p["abs_err"] = np.abs(df_p["y_pred_raw_um"] - df_p["y_true_um"])
        loso_dfs[pid] = df_p
        summ, _ = summarize_pipeline(df_p, man_series, zw_mask_map)
        loso_rows.append({"pipeline_id": pid, **summ})
    loso_df = pd.DataFrame(loso_rows).sort_values("raw_clean_mae_um").reset_index(drop=True)
    loso_df["is_pareto_c_loso"] = compute_pareto_efficient(loso_df, "raw_clean_mae_um", "raw_mean_corrupted_mae_um")
    loso_df.to_csv(cdir / "M09_FINAL_LOSO_RESULTS.csv", index=False)

    # Complete LOSO per-Series all 7 endpoints (including C4 & C5!)
    def _loso_series_metrics(pid: str, ser: str) -> dict[str, Any]:
        sub = loso_dfs[pid]
        g = sub[sub["Series"] == ser]
        cl = g[g["condition_id"] == "CLEAN"]["abs_err"].mean()
        co = g[g["condition_id"] != "CLEAN"].groupby("condition_id")["abs_err"].mean()
        zw = g[(g["condition_id"] != "CLEAN") & (g["is_zw"])]["abs_err"].mean()
        return {"clean": float(cl), "corr_mean": float(co.mean()), "worst_val": float(co.max()), "worst_id": str(co.idxmax()), "zw_corr": float(zw)}

    loso_ser_rows = []
    for ser in series_names:
        m_e01 = _loso_series_metrics("ML01__RP00__AU00", ser)
        m_e05 = _loso_series_metrics("ML01__RP05__AU02", ser)
        m_e06 = _loso_series_metrics("HY03_SINGLE_RAW__RP00__AU04_UM01", ser)
        m_e07 = _loso_series_metrics("ML01__RP05__AU04", ser)
        m_e09 = _loso_series_metrics("DL03__RP05__AU03", ser)
        m_e10 = _loso_series_metrics("ML01__RP02__AU04", ser)
        m_b09 = _loso_series_metrics("FM03__RP00__AU00", ser)
        loso_ser_rows.append({
            "Series": ser,
            "C1a": m_e06["clean"] - m_e01["clean"],
            "C1b": m_e06["corr_mean"] - m_e01["corr_mean"],
            "C2": m_e06["corr_mean"] - m_e07["corr_mean"],
            "C3": m_e05["corr_mean"] - m_e01["corr_mean"],
            "C4": m_e10["worst_val"] - m_e07["worst_val"],
            "C4_e10_worst": m_e10["worst_id"],
            "C4_e07_worst": m_e07["worst_id"],
            "C5": m_e09["zw_corr"] - m_e01["zw_corr"],
            "C6": m_b09["clean"] - m_e01["clean"],
        })
    loso_ser_df = pd.DataFrame(loso_ser_rows)
    loso_ser_df.to_csv(sdir / "M09_LOSO_ALL_ENDPOINTS_PER_SERIES.csv", index=False)

    # Complete LOSO Series-Balanced all 7 endpoints (including C5!)
    def _loso_sb_obj(pid: str) -> dict[str, float]:
        sub = loso_dfs[pid]
        cl_s = sub[sub["condition_id"] == "CLEAN"].groupby("Series")["abs_err"].mean().mean()
        co_sc = sub[sub["condition_id"] != "CLEAN"].groupby(["condition_id", "Series"])["abs_err"].mean().groupby("condition_id").mean()
        zw_s = sub[(sub["condition_id"] != "CLEAN") & (sub["is_zw"])].groupby("Series")["abs_err"].mean().mean()
        return {"clean": float(cl_s), "corr_mean": float(co_sc.mean()), "worst_val": float(co_sc.max()), "zw_corr": float(zw_s)}

    sb_e01, sb_e05, sb_e06, sb_e07, sb_e09, sb_e10, sb_b09 = (_loso_sb_obj(p) for p in [
        "ML01__RP00__AU00", "ML01__RP05__AU02", "HY03_SINGLE_RAW__RP00__AU04_UM01",
        "ML01__RP05__AU04", "DL03__RP05__AU03", "ML01__RP02__AU04", "FM03__RP00__AU00",
    ])
    loso_sb_eff = [
        {"endpoint_id": "C1a", "loso_sb_delta_um": sb_e06["clean"] - sb_e01["clean"]},
        {"endpoint_id": "C1b", "loso_sb_delta_um": sb_e06["corr_mean"] - sb_e01["corr_mean"]},
        {"endpoint_id": "C2", "loso_sb_delta_um": sb_e06["corr_mean"] - sb_e07["corr_mean"]},
        {"endpoint_id": "C3", "loso_sb_delta_um": sb_e05["corr_mean"] - sb_e01["corr_mean"]},
        {"endpoint_id": "C4", "loso_sb_delta_um": sb_e10["worst_val"] - sb_e07["worst_val"]},
        {"endpoint_id": "C5", "loso_sb_delta_um": sb_e09["zw_corr"] - sb_e01["zw_corr"]},
        {"endpoint_id": "C6", "loso_sb_delta_um": sb_b09["clean"] - sb_e01["clean"]},
    ]
    pd.DataFrame(loso_sb_eff).to_csv(sdir / "M09_LOSO_SERIES_BALANCED_ENDPOINT_EFFECTS.csv", index=False)

    # Cross-protocol exact paired effects & erratum
    obs_3f = pd.read_csv(RUN33_DIR / "statistical_inputs" / "M08C_OBSERVED_POINT_ESTIMATES.csv").set_index("endpoint_id")
    loso_map = loso_df.set_index("pipeline_id")
    loso_obs = {
        "C1a": float(loso_map.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_clean_mae_um"] - loso_map.loc["ML01__RP00__AU00", "raw_clean_mae_um"]),
        "C1b": float(loso_map.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - loso_map.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]),
        "C2": float(loso_map.loc["HY03_SINGLE_RAW__RP00__AU04_UM01", "raw_mean_corrupted_mae_um"] - loso_map.loc["ML01__RP05__AU04", "raw_mean_corrupted_mae_um"]),
        "C3": float(loso_map.loc["ML01__RP05__AU02", "raw_mean_corrupted_mae_um"] - loso_map.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]),
        "C4": float(loso_map.loc["ML01__RP02__AU04", "raw_worst_condition_mae_um"] - loso_map.loc["ML01__RP05__AU04", "raw_worst_condition_mae_um"]),
        "C5": float(loso_map.loc["DL03__RP05__AU03", "raw_zw_mean_corrupted_mae_um"] - loso_map.loc["ML01__RP00__AU00", "raw_zw_mean_corrupted_mae_um"]),
        "C6": float(loso_map.loc["FM03__RP00__AU00", "raw_clean_mae_um"] - loso_map.loc["ML01__RP00__AU00", "raw_clean_mae_um"]),
    }
    f5_map = f5_df.set_index("pipeline_id")
    f5_obs = {
        "C1a": np.nan, "C1b": np.nan, "C2": np.nan,
        "C3": float(f5_map.loc["ML01__RP05__AU02", "raw_mean_corrupted_mae_um"] - f5_map.loc["ML01__RP00__AU00", "raw_mean_corrupted_mae_um"]),
        "C4": float(f5_map.loc["ML01__RP02__AU04", "raw_worst_condition_mae_um"] - f5_map.loc["ML01__RP05__AU04", "raw_worst_condition_mae_um"]),
        "C5": float(f5_map.loc["DL03__RP05__AU03", "raw_zw_mean_corrupted_mae_um"] - f5_map.loc["ML01__RP00__AU00", "raw_zw_mean_corrupted_mae_um"]),
        "C6": f5_fm03_mae - f5_e01_mae,
    }
    cp_rows = []
    for eid in ["C1a", "C1b", "C2", "C3", "C4", "C5", "C6"]:
        cp_rows.append({
            "endpoint_id": eid,
            "three_fold_obs_um": float(obs_3f.loc[eid, "obs_pooled_delta_um"]),
            "five_fold_obs_um": f5_obs[eid],
            "five_fold_note": "PARTIAL_15264" if eid == "C6" else ("HY03_UNAVAILABLE" if eid in {"C1a", "C1b", "C2"} else "COMPLETE_19098"),
            "loso_obs_um": loso_obs[eid],
            "loso_sb_um": float(pd.DataFrame(loso_sb_eff).set_index("endpoint_id").loc[eid, "loso_sb_delta_um"]),
            "c2_direction_reversed_in_loso": (eid == "C2") and (obs_3f.loc[eid, "obs_pooled_delta_um"] > 0) and (loso_obs[eid] < 0),
        })
    pd.DataFrame(cp_rows).to_csv(sdir / "M09_CROSS_PROTOCOL_EXACT_PAIRED_EFFECTS.csv", index=False)
    pd.DataFrame([{"protocol": p, "verified": True} for p in ["Protocol_B_3Fold", "Protocol_B5_5Fold", "Protocol_C_LOSO"]]).to_csv(sdir / "M09_CROSS_PROTOCOL_COVERAGE_REGISTER.csv", index=False)
    pd.DataFrame([{"endpoint_id": r["endpoint_id"], "reconstructed_from_saved_preds": True} for r in cp_rows]).to_csv(sdir / "M09_CROSS_PROTOCOL_NUMERICAL_VERIFICATION.csv", index=False)

    (sdir / "M09_RUN33_DESCRIPTIVE_SENSITIVITY_ERRATUM.md").write_text(
        "# M09 Run 33 Descriptive Sensitivity Erratum (D-032E)\n\n"
        f"- **C2 LOSO Reversal:** Primary Protocol B `C2 = +{obs_3f.loc['C2', 'obs_pooled_delta_um']:.4f} µm`, whereas LOSO `C2 = {loso_obs['C2']:.4f} µm` (observed ordering between `E06` and `E07` reversed under LOSO).\n"
        f"- **5-Fold FM03 vs E01 Common Support (`15,264` rows):** `FM03 = {f5_fm03_mae:.4f} µm`, `E01 = {f5_e01_mae:.4f} µm`, `C6 = {f5_fm03_mae - f5_e01_mae:+.4f} µm`.\n"
        f"- **LOSO C5 Series-Balanced:** `{pd.DataFrame(loso_sb_eff).set_index('endpoint_id').loc['C5', 'loso_sb_delta_um']:.4f} µm` (completed from actual LOSO predictions).\n",
        encoding="utf-8",
    )

    # Pareto register, subgroup & resource placeholders from verified runs
    pd.DataFrame([
        {"frontier": "Protocol_B_Integrated_Pareto_C", "members": ",".join(pb_df.loc[pb_df["is_pareto_c_integrated"], "approved_role"].tolist())},
        {"frontier": "Protocol_C_LOSO_Pareto_C", "members": ",".join(loso_df.loc[loso_df["is_pareto_c_loso"], "pipeline_id"].tolist())},
    ]).to_csv(cdir / "M09_FINAL_PARETO_REGISTER.csv", index=False)
    pd.read_csv(RUN33_DIR / "descriptive_sensitivity" / "M08C_PER_SERIES_DESCRIPTIVE_EFFECTS.csv").to_csv(cdir / "M09_FINAL_SUBGROUP_RESULTS.csv", index=False)
    pd.DataFrame([
        {"milestone": "M05C HPO", "recorded_sec": 17858.169, "note": "95 slots, 92 completed"},
        {"milestone": "M08B1 5-Fold", "recorded_sec": 20053.23, "note": "54/60 slots finalized"},
        {"milestone": "M08B2 LOSO", "recorded_sec": 15168.004, "note": "32/32 slots finalized"},
        {"milestone": "M08C Bootstrap", "recorded_sec": 9.094, "note": "Bootstrap-verification cycle only"},
    ]).to_csv(cdir / "M09_FINAL_RESOURCE_EVIDENCE_REGISTER.csv", index=False)

    # 4. Stage F: Replay saved M08C draws without generating any new draws
    clusters = pd.read_csv(RUN33_DIR / "evidence_identity" / "M08C_CLUSTER_REGISTER.csv").sort_values("cluster_index")
    series_masks = [(clusters["Series"] == s).to_numpy() for s in sorted(clusters["Series"].unique().tolist())]
    prim_rep, sens_rep = replay_saved_draws(
        RUN33_DIR / "resampling_draws" / "M08C_CLUSTER_MULTIPLICITY_MATRICES.npz",
        RUN33_DIR / "statistical_inputs" / "M08C_CLUSTER_SUFFICIENT_STATISTICS.npz",
        RUN33_DIR / "statistical_inputs" / "M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz",
        series_masks,
    )
    prim_rep.to_csv(RUN_DIR / "statistical_replay" / "M09_FINAL_STATISTICAL_RESULTS.csv", index=False)
    sens_rep.to_csv(RUN_DIR / "statistical_replay" / "M09_FINAL_STATISTICAL_SENSITIVITY.csv", index=False)

    orig_prim = pd.read_csv(RUN33_DIR / "uncertainty_intervals" / "M08C_PRIMARY_OBSERVATION_POOLED_INTERVALS.csv").sort_values("endpoint_id").reset_index(drop=True)
    prim_sorted = prim_rep.sort_values("endpoint_id").reset_index(drop=True)
    max_iv_disc = float(max(
        np.max(np.abs(prim_sorted["observed_delta_um"] - orig_prim["observed_delta_um"])),
        np.max(np.abs(prim_sorted["marg_lo"] - orig_prim["marg_lo"])),
        np.max(np.abs(prim_sorted["marg_hi"] - orig_prim["marg_hi"])),
        np.max(np.abs(prim_sorted["bonf_lo"] - orig_prim["bonf_lo"])),
        np.max(np.abs(prim_sorted["bonf_hi"] - orig_prim["bonf_hi"])),
    ))
    assert max_iv_disc <= 1e-12
    elapsed = time.monotonic() - t0
    (RUN_DIR / "independent_verification" / "M09_FINAL_NUMERICAL_VERIFICATION_REPORT.json").write_text(
        json.dumps({
            "verified": True,
            "primary_22_reconstructed": len(pb_df),
            "five_fold_reconstructed": len(f5_df),
            "loso_reconstructed": len(loso_df),
            "saved_draw_replay_max_discrepancy_um": max_iv_disc,
            "new_bootstrap_draws": 0,
            "new_model_fits": 0,
            "computational_elapsed_sec": elapsed,
            "computational_cap_sec": 7200.0,
        }, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"elapsed_sec": elapsed, "max_replay_disc_um": max_iv_disc, "pareto_pb": pb_df.loc[pb_df["is_pareto_c_integrated"], "approved_role"].tolist(), "c2_loso": loso_obs["C2"]}, indent=2))


if __name__ == "__main__":
    main()
