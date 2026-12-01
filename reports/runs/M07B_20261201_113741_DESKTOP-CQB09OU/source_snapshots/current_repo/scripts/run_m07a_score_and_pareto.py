"""
scripts/run_m07a_score_and_pareto.py

Pool 3-fold OOF predictions (24 variants x 17 conditions x 12,216 rows = 4,984,128 rows),
compute all 22 M07A metric & Pareto tables, and run independent NumPy recomputation.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_preflight import sha256_file
from src.evaluation.metrics import (
    compute_engineering_tolerances,
    compute_measurement_agreement,
    compute_predictive_accuracy,
)

M03_REG_PATH = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PERTURBATION_REGISTER.yaml"


def _width_bin(y: np.ndarray) -> np.ndarray:
    b = np.full(len(y), "positive_gt_300", dtype=object)
    b[y == 0.0] = "zero_0"
    b[(y > 0.0) & (y <= 50.0)] = "gt0_50"
    b[(y > 50.0) & (y <= 150.0)] = "gt50_150"
    b[(y > 150.0) & (y <= 300.0)] = "gt150_300"
    return b


def _pareto_mask(clean_vals: np.ndarray, corr_vals: np.ndarray) -> np.ndarray:
    n = len(clean_vals)
    is_nd = np.ones(n, dtype=bool)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if (clean_vals[j] <= clean_vals[i]) and (corr_vals[j] <= corr_vals[i]) and (
                (clean_vals[j] < clean_vals[i]) or (corr_vals[j] < corr_vals[i])
            ):
                is_nd[i] = False
                break
    return is_nd


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M07A_*"))[-1]
    meta_df = pd.read_csv(run_dir / "splits" / "M07A_OOF_METADATA_REFERENCE.csv").sort_values("source_row_id").reset_index(drop=True)
    oof_ids = meta_df["source_row_id"].to_numpy(dtype=np.int64)
    y_true = meta_df["MANwidth"].to_numpy(dtype=np.float64)
    w_bins = _width_bin(y_true)
    zero_mask = (y_true == 0.0)
    id_to_pos = {int(rid): idx for idx, rid in enumerate(oof_ids)}

    reg = yaml.safe_load(M03_REG_PATH.read_text(encoding="utf-8"))
    all_conds = ["CLEAN"] + [c["id"] for c in (list(reg["m00_legacy_perturbations"]) + list(reg["expanded_perturbations"]))]
    corrupt_conds = [c for c in all_conds if c != "CLEAN"]
    cond_fam = {"CLEAN": "clean"}
    for c in list(reg["m00_legacy_perturbations"]) + list(reg["expanded_perturbations"]):
        cond_fam[c["id"]] = c["fn"].replace("apply_", "")

    manifest = yaml.safe_load((run_dir / "governance" / "M07A_EXECUTION_MANIFEST.yaml").read_text(encoding="utf-8"))
    models: List[str] = manifest["models"]
    reps: List[str] = manifest["representations"]
    folds: List[int] = manifest["folds"]

    fold_cond_raw: List[Dict[str, Any]] = []
    fold_cond_clip: List[Dict[str, Any]] = []
    oof_cond_raw: List[Dict[str, Any]] = []
    oof_cond_clip: List[Dict[str, Any]] = []
    cons_rows: List[Dict[str, Any]] = []
    agree_rows: List[Dict[str, Any]] = []
    tol_rows: List[Dict[str, Any]] = []
    zero_rows: List[Dict[str, Any]] = []
    neg_rows: List[Dict[str, Any]] = []
    sub_rows: List[Dict[str, Any]] = []
    fold_pred_manifest_rows: List[Dict[str, Any]] = []
    oof_manifest_rows: List[Dict[str, Any]] = []

    oof_clean_by_variant: Dict[str, np.ndarray] = {}
    oof_mae_by_var_cond: Dict[tuple, float] = {}
    fold_mae_by_var_fold_cond: Dict[tuple, float] = {}

    for mid in models:
        model_oof_chunks: List[pd.DataFrame] = []
        for rc in reps:
            vid = f"{mid}__{rc}"
            # Load all 3 folds
            fold_npzs = {}
            for k in folds:
                p = run_dir / "execution" / vid / f"fold_{k}" / "attempt_001" / "fold_predictions.npz"
                fold_npzs[k] = np.load(p)
                fold_pred_manifest_rows.append({"variant_id": vid, "fold_id": k, "path": str(p), "sha256": sha256_file(p)})

            # Reconstruct pooled OOF CLEAN first
            oof_clean = np.empty(len(oof_ids), dtype=np.float64)
            oof_fold_idx = np.empty(len(oof_ids), dtype=np.int64)
            for k in folds:
                fids = fold_npzs[k]["source_row_id"]
                fpred = fold_npzs[k]["pred__CLEAN"].astype(np.float64)
                pos = np.array([id_to_pos[int(r)] for r in fids], dtype=np.int64)
                oof_clean[pos] = fpred
                oof_fold_idx[pos] = k

                yt_f = y_true[pos]
                mr_f = compute_predictive_accuracy(yt_f, fpred)
                mc_f = compute_predictive_accuracy(yt_f, np.maximum(0.0, fpred))
                fold_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "fold_id": k, "condition_id": "CLEAN", **mr_f})
                fold_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "fold_id": k, "condition_id": "CLEAN", **mc_f})
                fold_mae_by_var_fold_cond[(vid, k, "CLEAN")] = mr_f["mae_um"]

            oof_clean_by_variant[vid] = oof_clean
            oof_clean_clip = np.maximum(0.0, oof_clean)
            c_agree = compute_measurement_agreement(y_true, oof_clean)
            c_tol = compute_engineering_tolerances(y_true, oof_clean)

            for cid in all_conds:
                oof_raw = np.empty(len(oof_ids), dtype=np.float64)
                for k in folds:
                    fids = fold_npzs[k]["source_row_id"]
                    fpred = fold_npzs[k][f"pred__{cid}"].astype(np.float64)
                    pos = np.array([id_to_pos[int(r)] for r in fids], dtype=np.int64)
                    oof_raw[pos] = fpred
                    if cid != "CLEAN":
                        yt_f = y_true[pos]
                        mr_f = compute_predictive_accuracy(yt_f, fpred)
                        mc_f = compute_predictive_accuracy(yt_f, np.maximum(0.0, fpred))
                        fold_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "fold_id": k, "condition_id": cid, **mr_f})
                        fold_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "fold_id": k, "condition_id": cid, **mc_f})
                        fold_mae_by_var_fold_cond[(vid, k, cid)] = mr_f["mae_um"]

                oof_clip = np.maximum(0.0, oof_raw)
                mr = compute_predictive_accuracy(y_true, oof_raw)
                mc = compute_predictive_accuracy(y_true, oof_clip)
                oof_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid, "perturbation_family": cond_fam[cid], **mr})
                oof_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid, "perturbation_family": cond_fam[cid], **mc})
                oof_mae_by_var_cond[(vid, cid)] = mr["mae_um"]

                ag = compute_measurement_agreement(y_true, oof_raw)
                agree_rows.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid, **ag, "ccc_delta_vs_clean": (ag["lins_ccc"] - c_agree["lins_ccc"]) if (ag["lins_ccc"] and c_agree["lins_ccc"]) else None})

                tl = compute_engineering_tolerances(y_true, oof_raw)
                t_rec: Dict[str, Any] = {"variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid, **tl}
                for t in [5, 10, 20, 50]:
                    ch = c_tol[f"within_{t}um_rate"]
                    rh = tl[f"within_{t}um_rate"]
                    t_rec[f"within_{t}um_pp_change"] = (rh - ch) * 100.0
                    t_rec[f"within_{t}um_retention_pct"] = (100.0 * rh / ch) if ch > 0 else None
                tol_rows.append(t_rec)

                neg_m = oof_raw < 0.0
                neg_rows.append({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid,
                    "neg_count": int(neg_m.sum()), "neg_rate_pct": float(100.0 * neg_m.mean()),
                    "min_raw_pred_um": float(oof_raw.min()), "raw_mae_um": mr["mae_um"], "clipped_mae_um": mc["mae_um"],
                })

                z_raw = oof_raw[zero_mask]
                z_clip = oof_clip[zero_mask]
                zero_rows.append({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid,
                    "n_zero_rows": int(zero_mask.sum()), "mean_raw_pred_um": float(z_raw.mean()),
                    "zero_raw_mae_um": float(np.abs(z_raw).mean()), "zero_clipped_mae_um": float(np.abs(z_clip).mean()),
                    "zero_neg_count": int((z_raw < 0.0).sum()),
                })

                if cid != "CLEAN":
                    dp = oof_raw - oof_clean
                    cons_rows.append({
                        "variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid,
                        "raw_mad_change_um": float(np.abs(dp).mean()),
                        "raw_rms_change_um": float(np.sqrt(np.mean(dp ** 2))),
                        "raw_p95_abs_change_um": float(np.percentile(np.abs(dp), 95)),
                    })

                for grp_col, grp_vals in [("Series", meta_df["Series"].to_numpy()), ("Stage", meta_df["Stage"].to_numpy()), ("width_bin", w_bins)]:
                    for gv in np.unique(grp_vals):
                        msk = (grp_vals == gv)
                        sub_rows.append({
                            "variant_id": vid, "model_id": mid, "representation_code": rc, "condition_id": cid,
                            "subgroup_type": grp_col, "subgroup_value": str(gv), "n_obs": int(msk.sum()),
                            "mae_um": float(np.mean(np.abs(oof_raw[msk] - y_true[msk]))),
                            "bias_um": float(np.mean(oof_raw[msk] - y_true[msk])),
                        })

                model_oof_chunks.append(pd.DataFrame({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "fold_id": oof_fold_idx,
                    "condition_id": cid, "source_row_id": oof_ids, "y_true_um": y_true,
                    "y_pred_raw_um": oof_raw, "y_pred_nonnegative_um": oof_clip,
                }))

        m_out_gz = run_dir / "predictions" / f"M07A_OOF_{mid}.csv.gz"
        m_df = pd.concat(model_oof_chunks, ignore_index=True)
        m_df.to_csv(m_out_gz, index=False, compression="gzip")
        oof_manifest_rows.append({"model_id": mid, "path": str(m_out_gz), "rows": int(len(m_df)), "sha256": sha256_file(m_out_gz)})

    # Save tables
    oof_raw_df = pd.DataFrame(oof_cond_raw)
    oof_clip_df = pd.DataFrame(oof_cond_clip)
    pd.DataFrame(fold_cond_raw).to_csv(run_dir / "metrics" / "M07A_FOLD_CONDITION_METRICS_RAW.csv", index=False)
    pd.DataFrame(fold_cond_clip).to_csv(run_dir / "metrics" / "M07A_FOLD_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    oof_raw_df.to_csv(run_dir / "metrics" / "M07A_OOF_CONDITION_METRICS_RAW.csv", index=False)
    oof_clip_df.to_csv(run_dir / "metrics" / "M07A_OOF_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(run_dir / "metrics" / "M07A_PREDICTION_CONSISTENCY.csv", index=False)
    pd.DataFrame(agree_rows).to_csv(run_dir / "metrics" / "M07A_MEASUREMENT_AGREEMENT.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(run_dir / "metrics" / "M07A_ANALYTICAL_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(zero_rows).to_csv(run_dir / "metrics" / "M07A_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(neg_rows).to_csv(run_dir / "metrics" / "M07A_NEGATIVE_PREDICTION_ANALYSIS.csv", index=False)
    pd.DataFrame(sub_rows).to_csv(run_dir / "metrics" / "M07A_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(fold_pred_manifest_rows).to_csv(run_dir / "predictions" / "M07A_FOLD_PREDICTION_MANIFEST.csv", index=False)
    (run_dir / "predictions" / "M07A_OOF_PREDICTION_MANIFEST.json").write_text(json.dumps({"partitions": oof_manifest_rows, "total_rows": sum(r["rows"] for r in oof_manifest_rows)}, indent=2), encoding="utf-8")
    (run_dir / "predictions" / "M07A_OOF_SCHEMA.md").write_text("# M07A OOF Prediction Schema\n\nColumns: `variant_id`, `model_id`, `representation_code`, `fold_id`, `condition_id`, `source_row_id`, `y_true_um`, `y_pred_raw_um`, `y_pred_nonnegative_um`.\n", encoding="utf-8")

    # Aggregate Raw & Nonnegative
    def _build_agg(df: pd.DataFrame) -> pd.DataFrame:
        rows = []
        for mid in models:
            for rc in reps:
                vid = f"{mid}__{rc}"
                sub_c = df[(df["variant_id"] == vid) & (df["condition_id"] == "CLEAN")].iloc[0]
                sub_p = df[(df["variant_id"] == vid) & (df["condition_id"] != "CLEAN")]
                w_idx = sub_p["mae_um"].idxmax()
                mean_corr = float(sub_p["mae_um"].mean())
                clean_m = float(sub_c["mae_um"])
                rows.append({
                    "variant_id": vid, "model_id": mid, "representation_code": rc,
                    "clean_mae_um": clean_m, "clean_rmse_um": float(sub_c["rmse_um"]),
                    "mean_corrupted_mae_um": mean_corr, "median_corrupted_mae_um": float(sub_p["mae_um"].median()),
                    "worst_condition_mae_um": float(sub_p.loc[w_idx, "mae_um"]),
                    "worst_condition_id": str(sub_p.loc[w_idx, "condition_id"]),
                    "mean_abs_degradation_um": mean_corr - clean_m,
                    "mean_rel_degradation_pct": 100.0 * (mean_corr - clean_m) / clean_m,
                })
        return pd.DataFrame(rows).sort_values("mean_corrupted_mae_um").reset_index(drop=True)

    agg_raw = _build_agg(oof_raw_df)
    agg_clip = _build_agg(oof_clip_df)
    agg_raw.to_csv(run_dir / "metrics" / "M07A_OOF_AGGREGATE_RAW.csv", index=False)
    agg_clip.to_csv(run_dir / "metrics" / "M07A_OOF_AGGREGATE_NONNEGATIVE.csv", index=False)

    # Matched RP00 comparisons + Pareto
    matched_rows = []
    within_pareto_rows = []
    for mid in models:
        sub_m = agg_raw[agg_raw["model_id"] == mid].copy().reset_index(drop=True)
        nd = _pareto_mask(sub_m["clean_mae_um"].to_numpy(), sub_m["mean_corrupted_mae_um"].to_numpy())
        sub_m["within_model_pareto"] = nd
        within_pareto_rows.append(sub_m)

        base = sub_m[sub_m["representation_code"] == "RP00"].iloc[0]
        for _, r in sub_m.iterrows():
            dc = float(r["clean_mae_um"] - base["clean_mae_um"])
            dr = float(r["mean_corrupted_mae_um"] - base["mean_corrupted_mae_um"])
            dw = float(r["worst_condition_mae_um"] - base["worst_condition_mae_um"])
            if r["representation_code"] == "RP00":
                cat = "BASELINE_RP00"
            elif dc < 0 and dr < 0:
                cat = "IMPROVES_BOTH"
            elif dc >= 0 and dr < 0:
                cat = "IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF"
            elif dc < 0 and dr >= 0:
                cat = "IMPROVES_CLEAN_WITH_ROBUSTNESS_TRADEOFF"
            else:
                cat = "WORSENS_BOTH"
            matched_rows.append({
                "model_id": mid, "representation_code": r["representation_code"], "variant_id": r["variant_id"],
                "clean_mae_um": r["clean_mae_um"], "mean_corrupted_mae_um": r["mean_corrupted_mae_um"],
                "worst_condition_mae_um": r["worst_condition_mae_um"],
                "delta_clean_mae_um": dc, "clean_improvement_pct": -100.0 * dc / float(base["clean_mae_um"]),
                "delta_mean_corrupted_mae_um": dr, "corrupted_improvement_pct": -100.0 * dr / float(base["mean_corrupted_mae_um"]),
                "delta_worst_mae_um": dw, "within_model_pareto": bool(r["within_model_pareto"]),
                "tradeoff_category": cat,
            })

    matched_df = pd.DataFrame(matched_rows)
    matched_df.to_csv(run_dir / "metrics" / "M07A_MATCHED_RAW_BASELINE_COMPARISON.csv", index=False)
    matched_df.to_csv(run_dir / "metrics" / "M07A_ENHANCEMENT_TRADEOFF_REGISTER.csv", index=False)
    pd.concat(within_pareto_rows, ignore_index=True).to_csv(run_dir / "metrics" / "M07A_WITHIN_MODEL_PARETO.csv", index=False)

    global_nd = _pareto_mask(agg_raw["clean_mae_um"].to_numpy(), agg_raw["mean_corrupted_mae_um"].to_numpy())
    g_df = agg_raw.copy()
    g_df["global_pareto"] = global_nd
    g_df.to_csv(run_dir / "metrics" / "M07A_GLOBAL_PARETO.csv", index=False)

    # Condition-level & fold-level effects
    cond_eff_rows = []
    for mid in models:
        for rc in reps:
            if rc == "RP00":
                continue
            vid, bvid = f"{mid}__{rc}", f"{mid}__RP00"
            for cid in all_conds:
                m_v = oof_mae_by_var_cond[(vid, cid)]
                m_b = oof_mae_by_var_cond[(bvid, cid)]
                cond_eff_rows.append({"model_id": mid, "representation_code": rc, "condition_id": cid, "rp00_mae_um": m_b, "variant_mae_um": m_v, "delta_mae_um": m_v - m_b})
    pd.DataFrame(cond_eff_rows).to_csv(run_dir / "metrics" / "M07A_CONDITION_LEVEL_REPRESENTATION_EFFECTS.csv", index=False)

    fold_eff_rows = []
    for mid in models:
        for rc in reps:
            if rc == "RP00":
                continue
            vid, bvid = f"{mid}__{rc}", f"{mid}__RP00"
            for k in folds:
                c_v = fold_mae_by_var_fold_cond[(vid, k, "CLEAN")]
                c_b = fold_mae_by_var_fold_cond[(bvid, k, "CLEAN")]
                r_v = float(np.mean([fold_mae_by_var_fold_cond[(vid, k, c)] for c in corrupt_conds]))
                r_b = float(np.mean([fold_mae_by_var_fold_cond[(bvid, k, c)] for c in corrupt_conds]))
                fold_eff_rows.append({"model_id": mid, "representation_code": rc, "fold_id": k, "delta_clean_mae_um": c_v - c_b, "delta_mean_corrupted_mae_um": r_v - r_b})
    pd.DataFrame(fold_eff_rows).to_csv(run_dir / "metrics" / "M07A_FOLD_LEVEL_REPRESENTATION_EFFECTS.csv", index=False)

    oof_raw_df[oof_raw_df["condition_id"] != "CLEAN"].groupby(["variant_id", "model_id", "representation_code", "perturbation_family"], as_index=False).agg(
        n_conditions=("condition_id", "count"), mean_mae_um=("mae_um", "mean"), max_mae_um=("mae_um", "max")
    ).to_csv(run_dir / "metrics" / "M07A_PERTURBATION_FAMILY_METRICS.csv", index=False)

    w_rows = []
    for vid in agg_raw["variant_id"]:
        sub = oof_raw_df[(oof_raw_df["variant_id"] == vid) & (oof_raw_df["condition_id"] != "CLEAN")].sort_values("mae_um", ascending=False).head(3)
        for rk, (_, r) in enumerate(sub.iterrows(), 1):
            w_rows.append({"worst_rank": rk, **r.to_dict()})
    pd.DataFrame(w_rows).to_csv(run_dir / "metrics" / "M07A_WORST_CONDITION_ANALYSIS.csv", index=False)

    res_df = pd.read_csv(run_dir / "resource_logs" / "M07A_RESOURCE_USAGE.csv")
    res_agg = res_df.groupby("variant_id", as_index=False).agg(total_fit_sec=("fit_sec", "sum"), total_elapsed_sec=("elapsed_sec", "sum"), max_rss_mb=("peak_rss_mb", "max"))
    agg_raw.merge(res_agg, on="variant_id", how="left").to_csv(run_dir / "metrics" / "M07A_ACCURACY_ROBUSTNESS_EFFICIENCY.csv", index=False)

    # Independent NumPy recomputation from saved M07A_OOF_{mid}.csv.gz
    max_mae_err = 0.0
    max_rmse_err = 0.0
    total_recomp_rows = 0
    oof_raw_idx = oof_raw_df.set_index(["variant_id", "condition_id"])
    for mid in models:
        df_m = pd.read_csv(run_dir / "predictions" / f"M07A_OOF_{mid}.csv.gz")
        total_recomp_rows += len(df_m)
        for (vid, cid), grp in df_m.groupby(["variant_id", "condition_id"]):
            re_mae = float(np.mean(np.abs(grp["y_pred_raw_um"].to_numpy() - grp["y_true_um"].to_numpy())))
            re_rmse = float(np.sqrt(np.mean((grp["y_pred_raw_um"].to_numpy() - grp["y_true_um"].to_numpy()) ** 2)))
            max_mae_err = max(max_mae_err, abs(re_mae - float(oof_raw_idx.loc[(vid, cid), "mae_um"])))
            max_rmse_err = max(max_rmse_err, abs(re_rmse - float(oof_raw_idx.loc[(vid, cid), "rmse_um"])))

    recomp = {
        "status": "PASS" if max(max_mae_err, max_rmse_err) < 1e-12 else "FAIL",
        "total_oof_rows_verified": total_recomp_rows,
        "oof_zero_width_rows": int(zero_mask.sum()),
        "oof_positive_width_rows": int((~zero_mask).sum()),
        "max_mae_diff": max_mae_err,
        "max_rmse_diff": max_rmse_err,
    }
    (run_dir / "verification" / "M07A_METRIC_RECOMPUTATION.json").write_text(json.dumps(recomp, indent=2), encoding="utf-8")

    print(json.dumps({
        "recomp": recomp,
        "global_pareto": g_df[g_df["global_pareto"]][["variant_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].to_dict(orient="records"),
        "top8": agg_raw[["variant_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um", "worst_condition_id"]].head(8).to_dict(orient="records"),
    }, indent=2))


if __name__ == "__main__":
    main()
