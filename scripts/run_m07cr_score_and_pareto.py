"""Run 21 (M07C-R): Pool 1,246,032 HY03 OOF predictions, compute metrics, comparisons, Pareto frontiers & independent recomputation."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]
RAW_CSV = ROOT / "data" / "raw" / "krkCMd_table.csv"

METRICS_DIR = M07CR_DIR / "metrics"
PRED_DIR = M07CR_DIR / "predictions"
VERIF_DIR = M07CR_DIR / "verification"
METRICS_DIR.mkdir(parents=True, exist_ok=True)
VERIF_DIR.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def compute_basic_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    err = y_pred - y_true
    ae = np.abs(err)
    mae = float(np.mean(ae))
    mse = float(np.mean(err ** 2))
    rmse = float(np.sqrt(mse))
    med_ae = float(np.median(ae))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = float(1.0 - np.sum(err ** 2) / ss_tot) if ss_tot > 0 else float("nan")
    bias = float(np.mean(err))
    p90 = float(np.quantile(ae, 0.90))
    p95 = float(np.quantile(ae, 0.95))
    max_ae = float(np.max(ae))
    denom_wape = float(np.sum(np.abs(y_true)))
    wape = float(100.0 * np.sum(ae) / denom_wape) if denom_wape > 0 else float("nan")
    return {
        "mae_um": mae, "rmse_um": rmse, "mse_um2": mse, "median_ae_um": med_ae,
        "r2": r2, "bias_um": bias, "p90_ae_um": p90, "p95_ae_um": p95,
        "max_ae_um": max_ae, "wape": wape,
    }


def compute_agreement(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    mu_t, mu_p = float(np.mean(y_true)), float(np.mean(y_pred))
    var_t, var_p = float(np.var(y_true, ddof=0)), float(np.var(y_pred, ddof=0))
    cov = float(np.mean((y_true - mu_t) * (y_pred - mu_p)))
    denom_ccc = var_t + var_p + (mu_t - mu_p) ** 2
    ccc = float(2.0 * cov / denom_ccc) if denom_ccc > 0 else float("nan")
    pr = float(pearsonr(y_true, y_pred)[0]) if (var_t > 0 and var_p > 0) else float("nan")
    sr = float(spearmanr(y_true, y_pred)[0]) if (var_t > 0 and var_p > 0) else float("nan")
    slope = float(cov / var_t) if var_t > 0 else float("nan")
    intercept = float(mu_p - slope * mu_t) if np.isfinite(slope) else float("nan")
    diff = y_pred - y_true
    md = float(np.mean(diff))
    sd = float(np.std(diff, ddof=1)) if len(diff) > 1 else 0.0
    return {
        "lins_ccc": ccc, "pearson_r": pr, "spearman_rho": sr,
        "calibration_slope": slope, "calibration_intercept_um": intercept,
        "bland_altman_mean_diff_um": md, "bland_altman_sd_diff_um": sd,
        "bland_altman_loa_lower_um": md - 1.96 * sd, "bland_altman_loa_upper_um": md + 1.96 * sd,
    }


def pareto_flags(df: pd.DataFrame) -> np.ndarray:
    c = df["clean_mae_um"].to_numpy(dtype=float)
    r = df["mean_corrupted_mae_um"].to_numpy(dtype=float)
    flags = np.ones(len(df), dtype=bool)
    for i in range(len(df)):
        for j in range(len(df)):
            if i != j and c[j] <= c[i] and r[j] <= r[i] and (c[j] < c[i] or r[j] < r[i]):
                flags[i] = False
                break
    return flags


def main() -> None:
    fold_files = sorted(PRED_DIR.glob("HY03-V0*__fold_*.csv.gz"))
    dfs = [pd.read_csv(p) for p in fold_files]
    all_df = pd.concat(dfs, ignore_index=True)

    # Save consolidated M07CR_OOF_HY03.csv.gz
    pooled_path = PRED_DIR / "M07CR_OOF_HY03.csv.gz"
    all_df.to_csv(pooled_path, index=False, compression="gzip")

    # Manifests & provenance
    (PRED_DIR / "M07CR_PREDICTION_SCHEMA.md").write_text(
        f"# M07C-R Prediction Schema\n\nColumns: `{', '.join(all_df.columns)}`\nTotal rows: `{len(all_df):,}`\n",
        encoding="utf-8",
    )
    fold_man = [
        {"file": p.name, "rows": len(d), "sha256": sha256_file(p)}
        for p, d in zip(fold_files, dfs)
    ]
    pd.DataFrame(fold_man).to_csv(PRED_DIR / "M07CR_FOLD_PREDICTION_MANIFEST.csv", index=False)
    (PRED_DIR / "M07CR_OOF_PREDICTION_MANIFEST.json").write_text(
        json.dumps({"pooled_file": pooled_path.name, "rows": len(all_df), "sha256": sha256_file(pooled_path)}, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([{"file": pooled_path.name, "rows": len(all_df), "unique_variants": int(all_df["variant_id"].nunique()), "unique_conditions": int(all_df["condition_id"].nunique())}]).to_csv(
        PRED_DIR / "M07CR_PREDICTION_PROVENANCE_REGISTER.csv", index=False
    )

    # Fold & Condition metrics
    fc_raw, fc_nn = [], []
    for (vid, k, cid), grp in all_df.groupby(["variant_id", "fold_id", "condition_id"]):
        yt = grp["y_true_um"].to_numpy(dtype=np.float64)
        yr = grp["y_pred_raw_um"].to_numpy(dtype=np.float64)
        yn = grp["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        fc_raw.append({"variant_id": vid, "fold_id": k, "condition_id": cid, **compute_basic_metrics(yt, yr)})
        fc_nn.append({"variant_id": vid, "fold_id": k, "condition_id": cid, **compute_basic_metrics(yt, yn)})
    pd.DataFrame(fc_raw).to_csv(METRICS_DIR / "M07CR_FOLD_CONDITION_METRICS_RAW.csv", index=False)
    pd.DataFrame(fc_nn).to_csv(METRICS_DIR / "M07CR_FOLD_CONDITION_METRICS_NONNEGATIVE.csv", index=False)

    oc_raw, oc_nn, agr_rows, neg_rows, tol_rows, cons_rows = [], [], [], [], [], []
    for vid, vgrp in all_df.groupby("variant_id"):
        clean_sub = vgrp[vgrp["condition_id"] == "CLEAN"].sort_values("source_row_id")
        clean_raw = clean_sub["y_pred_raw_um"].to_numpy(dtype=np.float64)
        clean_ae = np.abs(clean_raw - clean_sub["y_true_um"].to_numpy(dtype=np.float64))
        clean_hits = {t: float(np.mean(clean_ae <= t)) for t in [5, 10, 20, 50]}

        for cid, grp in vgrp.groupby("condition_id"):
            grp_s = grp.sort_values("source_row_id")
            yt = grp_s["y_true_um"].to_numpy(dtype=np.float64)
            yr = grp_s["y_pred_raw_um"].to_numpy(dtype=np.float64)
            yn = grp_s["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            m_r = compute_basic_metrics(yt, yr)
            m_n = compute_basic_metrics(yt, yn)
            oc_raw.append({"variant_id": vid, "condition_id": cid, **m_r})
            oc_nn.append({"variant_id": vid, "condition_id": cid, **m_n})
            agr_rows.append({"variant_id": vid, "condition_id": cid, **compute_agreement(yt, yr)})
            neg_cnt = int((yr < 0).sum())
            neg_rows.append({
                "variant_id": vid, "condition_id": cid, "neg_count": neg_cnt,
                "neg_rate_pct": 100.0 * neg_cnt / len(yr), "min_raw_pred_um": float(np.min(yr)),
                "raw_mae_um": m_r["mae_um"], "clipped_mae_um": m_n["mae_um"],
            })
            ae = np.abs(yr - yt)
            t_entry = {"variant_id": vid, "condition_id": cid}
            for t in [5, 10, 20, 50]:
                hr = float(np.mean(ae <= t))
                t_entry[f"within_{t}um_rate"] = hr
                t_entry[f"within_{t}um_retention_pct"] = (100.0 * hr / clean_hits[t]) if clean_hits[t] > 0 else float("nan")
            tol_rows.append(t_entry)
            diff_c = yr - clean_raw
            cons_rows.append({
                "variant_id": vid, "condition_id": cid,
                "raw_mad_change_um": float(np.mean(np.abs(diff_c))),
                "raw_rms_change_um": float(np.sqrt(np.mean(diff_c ** 2))),
                "mean_signed_shift_um": float(np.mean(diff_c)),
            })

    oc_raw_df = pd.DataFrame(oc_raw)
    oc_nn_df = pd.DataFrame(oc_nn)
    oc_raw_df.to_csv(METRICS_DIR / "M07CR_OOF_CONDITION_METRICS_RAW.csv", index=False)
    oc_nn_df.to_csv(METRICS_DIR / "M07CR_OOF_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(agr_rows).to_csv(METRICS_DIR / "M07CR_MEASUREMENT_AGREEMENT.csv", index=False)
    pd.DataFrame(neg_rows).to_csv(METRICS_DIR / "M07CR_NEGATIVE_PREDICTION_ANALYSIS.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(METRICS_DIR / "M07CR_ANALYTICAL_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(METRICS_DIR / "M07CR_PREDICTION_CONSISTENCY.csv", index=False)

    # Aggregate OOF Raw & Nonnegative
    def build_agg(cond_df: pd.DataFrame) -> pd.DataFrame:
        rows = []
        for vid, grp in cond_df.groupby("variant_id"):
            cl = grp[grp["condition_id"] == "CLEAN"].iloc[0]
            co = grp[grp["condition_id"] != "CLEAN"]
            worst = co.sort_values("mae_um", ascending=False).iloc[0]
            c_mae = float(cl["mae_um"])
            m_corr = float(co["mae_um"].mean())
            rows.append({
                "variant_id": vid,
                "source_phase": "NEW_M07CR_HY03",
                "clean_mae_um": c_mae,
                "clean_rmse_um": float(cl["rmse_um"]),
                "mean_corrupted_mae_um": m_corr,
                "median_corrupted_mae_um": float(co["mae_um"].median()),
                "worst_condition_mae_um": float(worst["mae_um"]),
                "worst_condition_id": str(worst["condition_id"]),
                "mean_abs_degradation_um": m_corr - c_mae,
                "mean_rel_degradation_pct": 100.0 * (m_corr - c_mae) / c_mae if c_mae > 0 else float("nan"),
            })
        return pd.DataFrame(rows).sort_values("mean_corrupted_mae_um").reset_index(drop=True)

    agg_raw = build_agg(oc_raw_df)
    agg_nn = build_agg(oc_nn_df)
    agg_raw.to_csv(METRICS_DIR / "M07CR_OOF_AGGREGATE_RAW.csv", index=False)
    agg_nn.to_csv(METRICS_DIR / "M07CR_OOF_AGGREGATE_NONNEGATIVE.csv", index=False)

    # Zero-width (3,167) and Positive-width (9,049)
    zw_rows, pw_rows = [], []
    for (vid, cid), grp in all_df.groupby(["variant_id", "condition_id"]):
        z = grp[grp["y_true_um"] == 0]
        p = grp[grp["y_true_um"] > 0]
        zr = z["y_pred_raw_um"].to_numpy(dtype=np.float64)
        zn = z["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        zw_rows.append({
            "variant_id": vid, "condition_id": cid, "n_zero_rows": len(z),
            "zero_raw_mae_um": float(np.mean(np.abs(zr))), "zero_clipped_mae_um": float(np.mean(zn)),
            "mean_raw_pred_um": float(np.mean(zr)), "neg_rate_pct": 100.0 * float(np.mean(zr < 0)),
        })
        pt = p["y_true_um"].to_numpy(dtype=np.float64)
        pr = p["y_pred_raw_um"].to_numpy(dtype=np.float64)
        pw_rows.append({
            "variant_id": vid, "condition_id": cid, "n_pos_rows": len(p),
            "pos_raw_mae_um": float(np.mean(np.abs(pr - pt))), "pos_bias_um": float(np.mean(pr - pt)),
        })
    zw_df = pd.DataFrame(zw_rows)
    pw_df = pd.DataFrame(pw_rows)
    zw_df.to_csv(METRICS_DIR / "M07CR_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pw_df.to_csv(METRICS_DIR / "M07CR_POSITIVE_WIDTH_ANALYSIS.csv", index=False)

    # Controlled comparisons A-E
    agg_map = agg_raw.set_index("variant_id").to_dict(orient="index")
    zw_corr_map = zw_df[zw_df["condition_id"] != "CLEAN"].groupby("variant_id")["zero_raw_mae_um"].mean().to_dict()
    pw_corr_map = pw_df[pw_df["condition_id"] != "CLEAN"].groupby("variant_id")["pos_raw_mae_um"].mean().to_dict()
    ctrl_pairs = [
        ("Comp_A_Raw_Aug", "HY03-V02", "HY03-V01"),
        ("Comp_B_Raw_vs_SNV", "HY03-V03", "HY03-V02"),
        ("Comp_C1_Dual_vs_Raw", "HY03-V05", "HY03-V02"),
        ("Comp_C2_Dual_vs_SNV", "HY03-V05", "HY03-V03"),
        ("Comp_D_Dual_Aug", "HY03-V05", "HY03-V04"),
        ("Comp_E_Gated_vs_Concat", "HY03-V06", "HY03-V05"),
    ]
    ctrl_rows = []
    for cname, cand, ref in ctrl_pairs:
        c, r = agg_map[cand], agg_map[ref]
        ctrl_rows.append({
            "comparison_id": cname, "candidate": cand, "reference": ref,
            "delta_clean_mae_um": c["clean_mae_um"] - r["clean_mae_um"],
            "delta_mean_corrupted_mae_um": c["mean_corrupted_mae_um"] - r["mean_corrupted_mae_um"],
            "delta_worst_mae_um": c["worst_condition_mae_um"] - r["worst_condition_mae_um"],
            "delta_zw_corr_mae_um": zw_corr_map[cand] - zw_corr_map[ref],
            "delta_pw_corr_mae_um": pw_corr_map[cand] - pw_corr_map[ref],
        })
    pd.DataFrame(ctrl_rows).to_csv(METRICS_DIR / "M07CR_CONTROLLED_VARIANT_COMPARISONS.csv", index=False)

    # 3 Pareto Frontiers + Baseline Anchor Comparisons
    fc_hist = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_M07A_M07B_COMBINED.csv")
    anchors = pd.read_csv(M07CR_DIR / "inherited_baselines" / "M07CR_BASELINE_ANCHOR_REGISTER.csv")
    anc_ids = anchors["variant_id"].tolist()

    # Frontier A: HY03 only (6)
    fa = agg_raw[["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].copy()
    fa["pareto_frontier_a"] = pareto_flags(fa)
    fa.to_csv(METRICS_DIR / "M07CR_HY03_PARETO.csv", index=False)

    # Frontier B: HY03 (6) + 7 principal anchors = 13
    fb_hist = fc_hist[fc_hist["variant_id"].isin(anc_ids)][["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]]
    fb = pd.concat([fa.drop(columns=["pareto_frontier_a"]), fb_hist], ignore_index=True)
    fb["pareto_frontier_b"] = pareto_flags(fb)
    fb.to_csv(METRICS_DIR / "M07CR_ANCHOR_PARETO.csv", index=False)

    # Frontier C: All 41 M07A/M07B + 6 HY03 = 47
    fc_base = fc_hist[["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]]
    fc = pd.concat([fa.drop(columns=["pareto_frontier_a"]), fc_base], ignore_index=True)
    fc["pareto_frontier_c"] = pareto_flags(fc)
    fc.to_csv(METRICS_DIR / "M07CR_COMBINED_M07A_M07B_M07C_PARETO.csv", index=False)

    # Anchor comparisons
    anc_comp_rows = []
    for _, h in fa.iterrows():
        for _, a in fb_hist.iterrows():
            dc = float(h["clean_mae_um"] - a["clean_mae_um"])
            dr = float(h["mean_corrupted_mae_um"] - a["mean_corrupted_mae_um"])
            cat = (
                "IMPROVES_BOTH" if (dc < 0 and dr < 0)
                else ("IMPROVES_ROBUSTNESS_CLEAN_TRADEOFF" if (dr < 0 and dc >= 0)
                      else ("IMPROVES_CLEAN_ROBUSTNESS_TRADEOFF" if (dc < 0 and dr >= 0) else "WORSENS_BOTH"))
            )
            anc_comp_rows.append({
                "candidate_id": h["variant_id"], "anchor_id": a["variant_id"],
                "delta_clean_mae_um": dc,
                "clean_error_reduction_pct": 100.0 * (a["clean_mae_um"] - h["clean_mae_um"]) / a["clean_mae_um"],
                "delta_mean_corrupted_mae_um": dr,
                "corrupted_error_reduction_pct": 100.0 * (a["mean_corrupted_mae_um"] - h["mean_corrupted_mae_um"]) / a["mean_corrupted_mae_um"],
                "tradeoff_category": cat,
            })
    pd.DataFrame(anc_comp_rows).to_csv(METRICS_DIR / "M07CR_BASELINE_ANCHOR_COMPARISONS.csv", index=False)
    pd.DataFrame(anc_comp_rows).to_csv(METRICS_DIR / "M07CR_ENHANCEMENT_TRADEOFF_REGISTER.csv", index=False)

    # Subgroup metrics (Series, Stage)
    raw_meta = pd.read_csv(RAW_CSV, usecols=["Series", "Stage"])
    raw_meta["source_row_id"] = np.arange(len(raw_meta), dtype=np.int64)
    sub_df = all_df.merge(raw_meta, on="source_row_id", how="left")
    sub_rows = []
    for stype in ["Series", "Stage"]:
        for (vid, sval), grp in sub_df.groupby(["variant_id", stype]):
            cl = grp[grp["condition_id"] == "CLEAN"]
            co = grp[grp["condition_id"] != "CLEAN"]
            sub_rows.append({
                "variant_id": vid, "subgroup_type": stype, "subgroup_value": str(sval),
                "n_obs_per_cond": len(cl),
                "clean_mae_um": float(np.mean(np.abs(cl["y_pred_raw_um"] - cl["y_true_um"]))),
                "mean_corrupted_mae_um": float(np.mean(np.abs(co["y_pred_raw_um"] - co["y_true_um"]))),
            })
    pd.DataFrame(sub_rows).to_csv(METRICS_DIR / "M07CR_SUBGROUP_METRICS.csv", index=False)

    # Independent NumPy recomputation verification
    max_mae_diff, max_rmse_diff = 0.0, 0.0
    for (vid, cid), grp in all_df.groupby(["variant_id", "condition_id"]):
        yt = grp["y_true_um"].to_numpy(dtype=np.float64)
        yr = grp["y_pred_raw_um"].to_numpy(dtype=np.float64)
        mae = float(np.sum(np.abs(yt - yr)) / len(yt))
        rmse = float(np.sqrt(np.sum((yt - yr) ** 2) / len(yt)))
        ref = oc_raw_df[(oc_raw_df["variant_id"] == vid) & (oc_raw_df["condition_id"] == cid)].iloc[0]
        max_mae_diff = max(max_mae_diff, abs(mae - float(ref["mae_um"])))
        max_rmse_diff = max(max_rmse_diff, abs(rmse - float(ref["rmse_um"])))

    recomp = {
        "status": "PASS" if (len(all_df) == 1246032 and max_mae_diff < 1e-12 and max_rmse_diff < 1e-12) else "FAIL",
        "total_new_rows": len(all_df),
        "max_mae_diff_um": max_mae_diff,
        "max_rmse_diff_um": max_rmse_diff,
    }
    (VERIF_DIR / "M07CR_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(json.dumps(recomp, indent=2), encoding="utf-8")

    print(json.dumps({
        "recomp": recomp,
        "hy03_leaderboard": agg_raw[["variant_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um", "worst_condition_id"]].to_dict(orient="records"),
        "frontier_b": fb[fb["pareto_frontier_b"]][["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um"]].to_dict(orient="records"),
    }, indent=2))


if __name__ == "__main__":
    main()
