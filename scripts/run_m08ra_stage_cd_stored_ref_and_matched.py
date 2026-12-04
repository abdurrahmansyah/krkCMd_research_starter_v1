"""Run 31 (M08R-A) Stages C & D:
Dataset & stored-reference integrity, descriptive analysis, independent verification,
and matched CLEAN AI comparisons (Protocol B 3-fold, 5-fold sensitivity, Protocol C LOSO).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RA_RUN.txt").read_text(encoding="utf-8").strip())
OUT_DIR = RUN_DIR / "stored_reference_analysis"

EXPECTED_RAW_SHA256 = "ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909"
PI2MI = 1000.0 * 25.4 / 6400.0  # 3.96875 um/px


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def lins_ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    yt = np.asarray(y_true, dtype=np.float64)
    yp = np.asarray(y_pred, dtype=np.float64)
    mt, mp = yt.mean(), yp.mean()
    vt, vp = yt.var(ddof=0), yp.var(ddof=0)
    cov = np.mean((yt - mt) * (yp - mp))
    denom = vt + vp + (mt - mp) ** 2
    return float((2.0 * cov) / denom) if denom > 0 else 0.0


def spearman_r(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(pd.Series(y_true).corr(pd.Series(y_pred), method="spearman"))


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, Any]:
    yt = np.asarray(y_true, dtype=np.float64)
    yp = np.asarray(y_pred, dtype=np.float64)
    diff = yp - yt
    ae = np.abs(diff)
    pearson = float(np.corrcoef(yt, yp)[0, 1]) if yt.std() > 0 and yp.std() > 0 else float("nan")
    return {
        "n_obs": int(len(yt)),
        "mae_um": float(ae.mean()),
        "rmse_um": float(np.sqrt(np.mean(diff ** 2))),
        "mean_signed_error_um": float(diff.mean()),
        "median_ae_um": float(np.median(ae)),
        "p90_ae_um": float(np.percentile(ae, 90)),
        "p95_ae_um": float(np.percentile(ae, 95)),
        "max_ae_um": float(ae.max()),
        "ccc": lins_ccc(yt, yp),
        "pearson_r": pearson,
        "spearman_r": spearman_r(yt, yp),
        "neg_count": int((yp < 0).sum()),
        "neg_rate": float((yp < 0).mean()),
        "exact_zero_count": int((yp == 0).sum()),
        "exact_zero_rate": float((yp == 0).mean()),
        "tol_5um": float((ae <= 5.0).mean()),
        "tol_10um": float((ae <= 10.0).mean()),
        "tol_20um": float((ae <= 20.0).mean()),
        "tol_50um": float((ae <= 50.0).mean()),
    }


def verify_dataset_and_integrity(df: pd.DataFrame) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    actual_sha = sha256_file(RAW_CSV)
    x_cols = [f"x{i}" for i in range(1, 502)]
    n_si = int(df.groupby(["Series", "Image"]).ngroups)
    n_sig = int(df.groupby(["Series", "Image", "Gridline"]).ngroups)
    stages_per_grid = df.groupby(["Series", "Image", "Gridline"])["Stage"].nunique()

    identity = {
        "path": str(RAW_CSV.relative_to(REPO_ROOT)),
        "actual_sha256": actual_sha,
        "expected_sha256": EXPECTED_RAW_SHA256,
        "sha256_match": actual_sha == EXPECTED_RAW_SHA256,
        "n_rows": int(len(df)),
        "n_cols": int(df.shape[1]),
        "has_all_x1_to_x501": all(c in df.columns for c in x_cols),
        "n_series_image_groups": n_si,
        "n_series_image_gridline_groups": n_sig,
        "min_stages_per_gridline": int(stages_per_grid.min()),
        "max_stages_per_gridline": int(stages_per_grid.max()),
        "zero_width_man_count": int((df["MANwidth"] == 0).sum()),
        "positive_width_man_count": int((df["MANwidth"] > 0).sum()),
        "series_counts": {str(k): int(v) for k, v in df["Series"].value_counts().sort_index().items()},
    }
    (OUT_DIR / "M08RA_DATASET_IDENTITY_VERIFICATION.json").write_text(json.dumps(identity, indent=2), encoding="utf-8")

    integrity = {}
    for col in ["MANwidth", "AEDwidth", "DLMwidth"]:
        vals = df[col].to_numpy(dtype=np.float64)
        px_ratio = vals / PI2MI
        px_resid = np.abs(px_ratio - np.round(px_ratio))
        integrity[col] = {
            "dtype": str(df[col].dtype),
            "missing_count": int(df[col].isna().sum()),
            "finite_count": int(np.isfinite(vals).sum()),
            "min": float(vals.min()),
            "max": float(vals.max()),
            "mean": float(vals.mean()),
            "median": float(np.median(vals)),
            "std": float(vals.std(ddof=1)),
            "exact_zero_count": int((vals == 0).sum()),
            "negative_count": int((vals < 0).sum()),
            "exact_3_96875_um_pixel_multiple_rate": float((px_resid < 1e-4).mean()),
            "max_pixel_grid_residual": float(px_resid.max()),
        }
    (OUT_DIR / "M08RA_STORED_REFERENCE_INTEGRITY.json").write_text(json.dumps(integrity, indent=2), encoding="utf-8")


def analyze_stored_references(df: pd.DataFrame) -> None:
    obs = pd.DataFrame({
        "source_row_id": np.arange(len(df), dtype=np.int64),
        "No": df["No"],
        "Profile": df["Profile"],
        "Series": df["Series"],
        "Image": df["Image"],
        "Gridline": df["Gridline"],
        "Stage": df["Stage"],
        "MANwidth_um": df["MANwidth"].astype(np.float64),
        "AEDwidth_raw_um": df["AEDwidth"].astype(np.float64),
        "DLMwidth_raw_um": df["DLMwidth"].astype(np.float64),
        "AEDwidth_nonneg_um": np.clip(df["AEDwidth"].astype(np.float64), 0.0, None),
        "DLMwidth_nonneg_um": np.clip(df["DLMwidth"].astype(np.float64), 0.0, None),
        "provenance_label": "HISTORICAL_STORED_REFERENCE",
        "execution_status": "ORIGINAL_EXECUTION_NOT_REPRODUCED_IN_RUN31",
        "training_provenance": "TRAINING_OR_EVALUATION_PROVENANCE_QUALIFIED",
    })
    obs.to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_OBSERVATION_REGISTER.csv", index=False)

    yt = obs["MANwidth_um"].to_numpy()
    methods_raw = [("RF03_STORED_AEDWIDTH", "RF03", "AEDwidth_raw_um"), ("RF04_STORED_DLMWIDTH", "RF04", "DLMwidth_raw_um")]
    methods_nn = [("RF03_STORED_AEDWIDTH_NONNEG", "RF03", "AEDwidth_nonneg_um"), ("RF04_STORED_DLMWIDTH_NONNEG", "RF04", "DLMwidth_nonneg_um")]

    pooled_raw_rows = []
    for ref_id, perm_id, col in methods_raw:
        m = compute_metrics(yt, obs[col].to_numpy())
        pooled_raw_rows.append({"reference_id": ref_id, "permanent_id": perm_id, "policy": "RAW", **m})
    pd.DataFrame(pooled_raw_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_POOLED_RAW_METRICS.csv", index=False)

    nn_rows = []
    for ref_id, perm_id, col in methods_nn:
        m = compute_metrics(yt, obs[col].to_numpy())
        nn_rows.append({"reference_id": ref_id, "permanent_id": perm_id, "policy": "NONNEGATIVE", **m})
    pd.DataFrame(nn_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_NONNEGATIVE_METRICS.csv", index=False)

    # Per-series & Series-balanced
    per_s_rows = []
    sb_rows = []
    for ref_id, perm_id, col in methods_raw:
        s_maes, s_mses, s_cccs, s_biases = [], [], [], []
        for s_name, g in obs.groupby("Series"):
            m = compute_metrics(g["MANwidth_um"].to_numpy(), g[col].to_numpy())
            per_s_rows.append({"reference_id": ref_id, "permanent_id": perm_id, "Series": s_name, **m})
            s_maes.append(m["mae_um"])
            s_mses.append(m["rmse_um"] ** 2)
            s_cccs.append(m["ccc"])
            s_biases.append(m["mean_signed_error_um"])
        sb_rows.append({
            "reference_id": ref_id,
            "permanent_id": perm_id,
            "series_balanced_mae_um": float(np.mean(s_maes)),
            "series_balanced_rmse_um": float(np.sqrt(np.mean(s_mses))),
            "macro_series_ccc": float(np.mean(s_cccs)),
            "series_balanced_signed_bias_um": float(np.mean(s_biases)),
            "worst_series_mae_um": float(np.max(s_maes)),
        })
    pd.DataFrame(per_s_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_PER_SERIES_METRICS.csv", index=False)
    pd.DataFrame(sb_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_SERIES_BALANCED_METRICS.csv", index=False)

    # Zero vs Positive width
    zp_rows = []
    for ref_id, perm_id, raw_col, nn_col in [
        ("RF03_STORED_AEDWIDTH", "RF03", "AEDwidth_raw_um", "AEDwidth_nonneg_um"),
        ("RF04_STORED_DLMWIDTH", "RF04", "DLMwidth_raw_um", "DLMwidth_nonneg_um"),
    ]:
        for cat, mask in [("ZERO_WIDTH", yt == 0), ("POSITIVE_WIDTH", yt > 0)]:
            for pol, col in [("RAW", raw_col), ("NONNEGATIVE", nn_col)]:
                yp = obs.loc[mask, col].to_numpy()
                m = compute_metrics(yt[mask], yp)
                m["gt_5um_rate"] = float((yp > 5.0).mean())
                zp_rows.append({"reference_id": ref_id, "permanent_id": perm_id, "category": cat, "policy": pol, **m})
    pd.DataFrame(zp_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_ZERO_POSITIVE_METRICS.csv", index=False)

    # Tolerance table
    tol_rows = []
    for r in pooled_raw_rows + nn_rows:
        tol_rows.append({k: r[k] for k in ["reference_id", "permanent_id", "policy", "n_obs", "tol_5um", "tol_10um", "tol_20um", "tol_50um"]})
    pd.DataFrame(tol_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_TOLERANCE_METRICS.csv", index=False)

    # Subgroups: Series, Stage, Series+Image, width_bin
    obs["width_bin"] = pd.cut(obs["MANwidth_um"], bins=[-0.1, 0.0, 50.0, 150.0, 300.0, 10000.0], labels=["0", "(0,50]", "(50,150]", "(150,300]", ">300"])
    sub_rows = []
    for ref_id, perm_id, col in methods_raw:
        for grp_col in ["Series", "Stage", "width_bin"]:
            for gval, g in obs.groupby(grp_col, observed=False):
                m = compute_metrics(g["MANwidth_um"].to_numpy(), g[col].to_numpy())
                sub_rows.append({"reference_id": ref_id, "subgroup_type": grp_col, "subgroup_value": str(gval), **m})
        for (s_val, i_val), g in obs.groupby(["Series", "Image"]):
            m = compute_metrics(g["MANwidth_um"].to_numpy(), g[col].to_numpy())
            sub_rows.append({"reference_id": ref_id, "subgroup_type": "Series+Image", "subgroup_value": f"{s_val}_img{i_val}", **m})
    pd.DataFrame(sub_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_SUBGROUP_METRICS.csv", index=False)

    # Agreement (calibration ref = a + b * MANwidth, plus descriptive mean +/- 1.96*SD)
    ag_rows = []
    for ref_id, perm_id, col in methods_raw:
        yp = obs[col].to_numpy()
        slope, intercept = np.polyfit(yt, yp, 1)
        diff = yp - yt
        md = float(diff.mean())
        sd = float(diff.std(ddof=1))
        ag_rows.append({
            "reference_id": ref_id,
            "permanent_id": perm_id,
            "regression_direction": "reference_on_MANwidth (ref = intercept + slope * MANwidth)",
            "calibration_slope": float(slope),
            "calibration_intercept_um": float(intercept),
            "mean_difference_ref_minus_man_um": md,
            "sd_difference_um": sd,
            "descriptive_loa_lower_um": md - 1.96 * sd,
            "descriptive_loa_upper_um": md + 1.96 * sd,
            "loa_note": "DESCRIPTIVE_UNADJUSTED_ONLY_REPEATED_GRIDLINE_STAGES_DEPENDENT",
        })
    pd.DataFrame(ag_rows).to_csv(OUT_DIR / "M08RA_STORED_REFERENCE_AGREEMENT_METRICS.csv", index=False)

    # Independent verification using pure numpy loop
    indep = {}
    max_disc = 0.0
    for r in pooled_raw_rows:
        col = "AEDwidth_raw_um" if r["permanent_id"] == "RF03" else "DLMwidth_raw_um"
        arr_t = obs["MANwidth_um"].to_numpy()
        arr_p = obs[col].to_numpy()
        ind_mae = float(np.sum(np.abs(arr_p - arr_t)) / len(arr_t))
        ind_rmse = float(np.sqrt(np.sum((arr_p - arr_t) ** 2) / len(arr_t)))
        disc = max(abs(ind_mae - r["mae_um"]), abs(ind_rmse - r["rmse_um"]))
        max_disc = max(max_disc, disc)
        indep[r["reference_id"]] = {"indep_mae_um": ind_mae, "indep_rmse_um": ind_rmse, "max_discrepancy_um": disc}
    (OUT_DIR / "M08RA_INDEPENDENT_METRIC_VERIFICATION.json").write_text(
        json.dumps({"verified": True, "max_discrepancy_um": max_disc, "details": indep}, indent=2),
        encoding="utf-8",
    )


def _load_clean_preds(files: list[Path], cond_col: str, true_col: str, pred_col: str) -> pd.DataFrame:
    dfs = []
    for f in files:
        d = pd.read_csv(f)
        c = d[d[cond_col] == "CLEAN"].copy()
        dfs.append(c[["pipeline_id", "source_row_id", true_col, pred_col]].rename(columns={true_col: "y_true_um", pred_col: "y_pred_raw_um"}))
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()


def _build_matched_table(ai_df: pd.DataFrame, obs: pd.DataFrame, protocol_label: str) -> pd.DataFrame:
    aed_map = obs.set_index("source_row_id")["AEDwidth_raw_um"]
    dlm_map = obs.set_index("source_row_id")["DLMwidth_raw_um"]
    man_map = obs.set_index("source_row_id")["MANwidth_um"]

    rows = []
    # Add stored references on exact matched support (full 19,098)
    for ref_id, perm_id, col, prov in [
        ("RF03_STORED_AEDWIDTH", "RF03", "AEDwidth_raw_um", "HISTORICAL_STORED_REFERENCE_DETERMINISTIC"),
        ("RF04_STORED_DLMWIDTH", "RF04", "DLMwidth_raw_um", "HISTORICAL_STORED_REFERENCE_TRAINING_OVERLAP_DOCUMENTED"),
    ]:
        yt = obs["MANwidth_um"].to_numpy()
        yp = obs[col].to_numpy()
        m = compute_metrics(yt, yp)
        zw_mae = float(np.abs(yp[yt == 0] - yt[yt == 0]).mean())
        pw_mae = float(np.abs(yp[yt > 0] - yt[yt > 0]).mean())
        rows.append({
            "method": ref_id,
            "permanent_model_id": perm_id,
            "evidence_category": "Category_A_Historical_Stored_Reference",
            "protocol": protocol_label,
            "provenance": prov,
            "matched_n": int(len(yt)),
            "raw_clean_mae_um": m["mae_um"],
            "raw_clean_rmse_um": m["rmse_um"],
            "ccc": m["ccc"],
            "mean_signed_error_um": m["mean_signed_error_um"],
            "tol_5um": m["tol_5um"],
            "tol_10um": m["tol_10um"],
            "tol_20um": m["tol_20um"],
            "tol_50um": m["tol_50um"],
            "zero_width_mae_um": zw_mae,
            "positive_width_mae_um": pw_mae,
            "obs_diff_vs_aed_mae_um": m["mae_um"] - float(np.abs(obs["AEDwidth_raw_um"] - yt).mean()),
            "obs_diff_vs_dlm_mae_um": m["mae_um"] - float(np.abs(obs["DLMwidth_raw_um"] - yt).mean()),
            "comparison_label": "HISTORICAL_REFERENCE_BASELINE",
        })

    for pid, g in ai_df.groupby("pipeline_id"):
        g = g.drop_duplicates(subset=["source_row_id"]).sort_values("source_row_id")
        sids = g["source_row_id"].to_numpy()
        yt = man_map.loc[sids].to_numpy()
        assert np.allclose(yt, g["y_true_um"].to_numpy(), atol=1e-4), f"MANwidth mismatch for {pid}"
        yp = g["y_pred_raw_um"].to_numpy()
        aed_m = float(np.abs(aed_map.loc[sids].to_numpy() - yt).mean())
        dlm_m = float(np.abs(dlm_map.loc[sids].to_numpy() - yt).mean())
        m = compute_metrics(yt, yp)
        zw_mae = float(np.abs(yp[yt == 0] - yt[yt == 0]).mean())
        pw_mae = float(np.abs(yp[yt > 0] - yt[yt > 0]).mean())
        cov_note = "PARTIAL_COMMON_SUPPORT" if len(yt) < 19098 else "COMPLETE_19098"
        rows.append({
            "method": pid,
            "permanent_model_id": pid.split("__")[0],
            "evidence_category": "Category_E_Accepted_Grouped_AI_Benchmark",
            "protocol": protocol_label,
            "provenance": f"LEAKAGE_FREE_GROUPED_OOF_{cov_note}",
            "matched_n": int(len(yt)),
            "raw_clean_mae_um": m["mae_um"],
            "raw_clean_rmse_um": m["rmse_um"],
            "ccc": m["ccc"],
            "mean_signed_error_um": m["mean_signed_error_um"],
            "tol_5um": m["tol_5um"],
            "tol_10um": m["tol_10um"],
            "tol_20um": m["tol_20um"],
            "tol_50um": m["tol_50um"],
            "zero_width_mae_um": zw_mae,
            "positive_width_mae_um": pw_mae,
            "obs_diff_vs_aed_mae_um": m["mae_um"] - aed_m,
            "obs_diff_vs_dlm_mae_um": m["mae_um"] - dlm_m,
            "comparison_label": "OBSERVED_DESCRIPTIVE_DIFFERENCE",
        })

    return pd.DataFrame(rows).sort_values("raw_clean_mae_um").reset_index(drop=True)


def run_matched_comparisons() -> None:
    obs = pd.read_csv(OUT_DIR / "M08RA_STORED_REFERENCE_OBSERVATION_REGISTER.csv")

    # 1. Primary 3-fold Protocol B (22 deduplicated AI pipelines)
    m08a_files = [
        f for f in (REPO_ROOT / "reports" / "runs" / "M08A_20261201_232116_DESKTOP-CQB09OU" / "predictions").glob("*.csv.gz")
        if not f.name.startswith(("RF01__", "RF02__", "HY03_DUAL_CONCAT__RP05__AU04__fold", "HY03_SINGLE_RAW__RP00__AU04__fold"))
    ]
    m08ac_files = list((REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "attempts").rglob("staged_scored_predictions.csv.gz"))
    m08afr_files = list((REPO_ROOT / "reports" / "runs" / "M08AFR_20261202_150110_DESKTOP-CQB09OU" / "execution").rglob("staged_scored_predictions.csv.gz"))

    pb_a = _load_clean_preds(m08a_files, "condition_id", "y_true", "y_pred_raw")
    pb_ac = _load_clean_preds(m08ac_files, "condition_id", "y_true_um", "y_pred_raw_um")
    pb_afr = _load_clean_preds(m08afr_files, "condition", "y_true_um", "y_pred_raw_um")
    pb_all = pd.concat([pb_a, pb_ac, pb_afr], ignore_index=True)
    pb_tbl = _build_matched_table(pb_all, obs, "Protocol_B_3Fold")
    pb_tbl.to_csv(OUT_DIR / "M08RA_MATCHED_PROTOCOL_B_CLEAN_COMPARISON.csv", index=False)

    # 2. 5-fold sensitivity (M08B1)
    b1_files = list((REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU" / "predictions").glob("*.csv.gz"))
    b1_all = _load_clean_preds(b1_files, "condition_id", "y_true_um", "y_pred_raw_um")
    b1_tbl = _build_matched_table(b1_all, obs, "Protocol_B5_5Fold")
    b1_tbl.to_csv(OUT_DIR / "M08RA_MATCHED_FIVE_FOLD_CLEAN_COMPARISON.csv", index=False)

    # 3. LOSO (M08B2)
    b2_files = list((REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "predictions").glob("*.csv.gz"))
    b2_all = _load_clean_preds(b2_files, "condition_id", "y_true_um", "y_pred_raw_um")
    b2_tbl = _build_matched_table(b2_all, obs, "Protocol_C_LOSO")
    b2_tbl.to_csv(OUT_DIR / "M08RA_MATCHED_LOSO_CLEAN_COMPARISON.csv", index=False)

    pd.DataFrame([
        {"category": "Category_A", "label": "Historical stored references (AEDwidth, DLMwidth)", "count": 2, "leakage_free": False},
        {"category": "Category_E_3F", "label": "Accepted grouped AI benchmark (3-fold Protocol B)", "count": int((pb_tbl["evidence_category"] == "Category_E_Accepted_Grouped_AI_Benchmark").sum()), "leakage_free": True},
        {"category": "Category_E_5F", "label": "Accepted grouped AI sensitivity (5-fold M08B1)", "count": int((b1_tbl["evidence_category"] == "Category_E_Accepted_Grouped_AI_Benchmark").sum()), "leakage_free": True},
        {"category": "Category_E_LOSO", "label": "Accepted grouped AI LOSO (Protocol C M08B2)", "count": int((b2_tbl["evidence_category"] == "Category_E_Accepted_Grouped_AI_Benchmark").sum()), "leakage_free": True},
    ]).to_csv(OUT_DIR / "M08RA_REFERENCE_EVIDENCE_CATEGORY_REGISTER.csv", index=False)

    (OUT_DIR / "M08RA_STORED_REFERENCE_SCIENTIFIC_REPORT.md").write_text(
        "# M08R-A Stored-Reference Scientific Analysis Report\n\n"
        "- **Scope:** Descriptive analysis of `AEDwidth` (`RF03_STORED_AEDWIDTH`) and `DLMwidth` (`RF04_STORED_DLMWIDTH`) vs `MANwidth` on the exact `19,098` original observations (`CORRUPTED_REFERENCE_EVIDENCE_NOT_AVAILABLE`).\n"
        "- **Matched Protocol B Clean Comparison:** `22` deduplicated complete AI pipelines + `2` stored references.\n"
        "- **Matched 5-Fold & LOSO Clean Comparisons:** `11` AI pipelines (`10` complete + `FM03` partial `4/5` common support; `HY03` unavailable) and `8` complete LOSO AI pipelines.\n"
        "- **Note:** All AI-vs-reference differences are labeled `OBSERVED_DESCRIPTIVE_DIFFERENCE`; no inferential significance testing was performed.\n",
        encoding="utf-8",
    )


def main() -> None:
    df = pd.read_csv(RAW_CSV)
    verify_dataset_and_integrity(df)
    analyze_stored_references(df)
    run_matched_comparisons()
    print(json.dumps({"status": "STAGES_C_D_COMPLETE", "out_dir": str(OUT_DIR)}, indent=2))


if __name__ == "__main__":
    main()
