"""
scripts/run_m07b_score_and_pareto.py

Pool 3-fold OOF predictions for the 17 new M07B variants (3,530,424 rows),
combine with the 8 inherited M07A AU00 baselines (without repeating AU00 inference),
compute 3-level comparisons, 3 Pareto frontiers, zero-width/reliability tables,
and run independent NumPy recomputation.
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
from src.features.m07b_augmentation import AUTHORIZED_MATRIX, INHERITED_AU00_PIPELINES

M07A_DIR = REPO_ROOT / "reports" / "runs" / "M07A_20261201_092725_DESKTOP-CQB09OU"
M03_REG_PATH = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PERTURBATION_REGISTER.yaml"

RELATED_FAMILIES = {"brightness_shift", "contrast_scale", "gaussian_noise", "combined_corruption"}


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
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M07B_*"))[-1]
    meta_df = pd.read_csv(M07A_DIR / "splits" / "M07A_OOF_METADATA_REFERENCE.csv").sort_values("source_row_id").reset_index(drop=True)
    oof_ids = meta_df["source_row_id"].to_numpy(dtype=np.int64)
    y_true = meta_df["MANwidth"].to_numpy(dtype=np.float64)
    w_bins = _width_bin(y_true)
    zero_mask = (y_true == 0.0)
    pos_mask = ~zero_mask
    id_to_pos = {int(rid): idx for idx, rid in enumerate(oof_ids)}

    reg = yaml.safe_load(M03_REG_PATH.read_text(encoding="utf-8"))
    all_conds = ["CLEAN"] + [c["id"] for c in (list(reg["m00_legacy_perturbations"]) + list(reg["expanded_perturbations"]))]
    cond_fam = {"CLEAN": "clean"}
    for c in list(reg["m00_legacy_perturbations"]) + list(reg["expanded_perturbations"]):
        cond_fam[c["id"]] = c["fn"].replace("apply_", "")

    folds = [0, 1, 2]
    fold_cond_raw, fold_cond_clip = [], []
    oof_cond_raw, oof_cond_clip = [], []
    cons_rows, agree_rows, tol_rows = [], [], []
    zero_rows, pos_rows, neg_rows, sub_rows = [], [], [], []
    fold_pred_manifest_rows, oof_manifest_rows, prov_reg_rows = [], [], []

    new_oof_mae: Dict[tuple, float] = {}
    new_fold_mae: Dict[tuple, float] = {}

    for mid in ["ML01", "ML05", "DL03"]:
        model_chunks: List[pd.DataFrame] = []
        model_cells = [(r, a) for m, r, a in AUTHORIZED_MATRIX if m == mid]
        for rc, ac in model_cells:
            vid = f"{mid}__{rc}__{ac}"
            fold_npzs = {}
            for k in folds:
                p = run_dir / "execution" / vid / f"fold_{k}" / "attempt_001" / "fold_predictions.npz"
                fold_npzs[k] = np.load(p)
                fold_pred_manifest_rows.append({"variant_id": vid, "fold_id": k, "path": str(p), "sha256": sha256_file(p)})
                prov_reg_rows.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "attempt_id": "attempt_001"})

            oof_clean = np.empty(len(oof_ids), dtype=np.float64)
            oof_fold_idx = np.empty(len(oof_ids), dtype=np.int64)
            for k in folds:
                fids = fold_npzs[k]["source_row_id"]
                fpred = fold_npzs[k]["pred__CLEAN"].astype(np.float64)
                pos = np.array([id_to_pos[int(r)] for r in fids], dtype=np.int64)
                oof_clean[pos] = fpred
                oof_fold_idx[pos] = k
                mr_f = compute_predictive_accuracy(y_true[pos], fpred)
                mc_f = compute_predictive_accuracy(y_true[pos], np.maximum(0.0, fpred))
                fold_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": "CLEAN", **mr_f})
                fold_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": "CLEAN", **mc_f})
                new_fold_mae[(vid, k, "CLEAN")] = mr_f["mae_um"]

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
                        mr_f = compute_predictive_accuracy(y_true[pos], fpred)
                        mc_f = compute_predictive_accuracy(y_true[pos], np.maximum(0.0, fpred))
                        fold_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": cid, **mr_f})
                        fold_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": cid, **mc_f})
                        new_fold_mae[(vid, k, cid)] = mr_f["mae_um"]

                oof_clip = np.maximum(0.0, oof_raw)
                mr = compute_predictive_accuracy(y_true, oof_raw)
                mc = compute_predictive_accuracy(y_true, oof_clip)
                oof_cond_raw.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "condition_id": cid, "perturbation_family": cond_fam[cid], **mr})
                oof_cond_clip.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "condition_id": cid, "perturbation_family": cond_fam[cid], **mc})
                new_oof_mae[(vid, cid)] = mr["mae_um"]

                ag = compute_measurement_agreement(y_true, oof_raw)
                agree_rows.append({"variant_id": vid, "condition_id": cid, **ag, "ccc_delta_vs_clean": (ag["lins_ccc"] - c_agree["lins_ccc"]) if (ag["lins_ccc"] and c_agree["lins_ccc"]) else None})

                tl = compute_engineering_tolerances(y_true, oof_raw)
                t_rec: Dict[str, Any] = {"variant_id": vid, "condition_id": cid, **tl}
                for t in [5, 10, 20, 50]:
                    ch = c_tol[f"within_{t}um_rate"]
                    rh = tl[f"within_{t}um_rate"]
                    t_rec[f"within_{t}um_pp_change"] = (rh - ch) * 100.0
                    t_rec[f"within_{t}um_retention_pct"] = (100.0 * rh / ch) if ch > 0 else None
                tol_rows.append(t_rec)

                neg_m = oof_raw < 0.0
                neg_rows.append({"variant_id": vid, "condition_id": cid, "neg_count": int(neg_m.sum()), "neg_rate_pct": float(100.0 * neg_m.mean()), "min_raw_pred_um": float(oof_raw.min()), "raw_mae_um": mr["mae_um"], "clipped_mae_um": mc["mae_um"]})

                z_raw, z_clip = oof_raw[zero_mask], oof_clip[zero_mask]
                zero_rows.append({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "condition_id": cid,
                    "n_zero_rows": int(zero_mask.sum()), "mean_raw_pred_um": float(z_raw.mean()),
                    "zero_raw_mae_um": float(np.abs(z_raw).mean()), "zero_clipped_mae_um": float(np.abs(z_clip).mean()),
                    "zero_neg_count": int((z_raw < 0.0).sum()),
                })
                p_raw = oof_raw[pos_mask]
                p_true = y_true[pos_mask]
                pos_rows.append({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "condition_id": cid,
                    "n_pos_rows": int(pos_mask.sum()), "pos_raw_mae_um": float(np.mean(np.abs(p_raw - p_true))),
                    "pos_bias_um": float(np.mean(p_raw - p_true)),
                })

                if cid != "CLEAN":
                    dp = oof_raw - oof_clean
                    cons_rows.append({"variant_id": vid, "condition_id": cid, "raw_mad_change_um": float(np.abs(dp).mean()), "raw_rms_change_um": float(np.sqrt(np.mean(dp ** 2)))})

                for grp_col, grp_vals in [("Series", meta_df["Series"].to_numpy()), ("Stage", meta_df["Stage"].to_numpy()), ("width_bin", w_bins)]:
                    for gv in np.unique(grp_vals):
                        msk = (grp_vals == gv)
                        sub_rows.append({"variant_id": vid, "condition_id": cid, "subgroup_type": grp_col, "subgroup_value": str(gv), "n_obs": int(msk.sum()), "mae_um": float(np.mean(np.abs(oof_raw[msk] - y_true[msk]))), "bias_um": float(np.mean(oof_raw[msk] - y_true[msk]))})

                model_chunks.append(pd.DataFrame({
                    "variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac,
                    "fold_id": oof_fold_idx, "condition_id": cid, "source_row_id": oof_ids,
                    "y_true_um": y_true, "y_pred_raw_um": oof_raw, "y_pred_nonnegative_um": oof_clip,
                }))

        m_gz = run_dir / "predictions" / f"M07B_OOF_{mid}.csv.gz"
        m_df = pd.concat(model_chunks, ignore_index=True)
        m_df.to_csv(m_gz, index=False, compression="gzip")
        oof_manifest_rows.append({"model_id": mid, "path": str(m_gz), "rows": int(len(m_df)), "sha256": sha256_file(m_gz)})

    oof_raw_df = pd.DataFrame(oof_cond_raw)
    oof_clip_df = pd.DataFrame(oof_cond_clip)
    pd.DataFrame(fold_cond_raw).to_csv(run_dir / "metrics" / "M07B_FOLD_CONDITION_METRICS_RAW.csv", index=False)
    pd.DataFrame(fold_cond_clip).to_csv(run_dir / "metrics" / "M07B_FOLD_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    oof_raw_df.to_csv(run_dir / "metrics" / "M07B_OOF_CONDITION_METRICS_RAW.csv", index=False)
    oof_clip_df.to_csv(run_dir / "metrics" / "M07B_OOF_CONDITION_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(run_dir / "metrics" / "M07B_PREDICTION_CONSISTENCY.csv", index=False)
    pd.DataFrame(agree_rows).to_csv(run_dir / "metrics" / "M07B_MEASUREMENT_AGREEMENT.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(run_dir / "metrics" / "M07B_ANALYTICAL_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(zero_rows).to_csv(run_dir / "metrics" / "M07B_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(pos_rows).to_csv(run_dir / "metrics" / "M07B_POSITIVE_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(neg_rows).to_csv(run_dir / "metrics" / "M07B_NEGATIVE_PREDICTION_ANALYSIS.csv", index=False)
    pd.DataFrame(sub_rows).to_csv(run_dir / "metrics" / "M07B_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(fold_pred_manifest_rows).to_csv(run_dir / "predictions" / "M07B_FOLD_PREDICTION_MANIFEST.csv", index=False)
    pd.DataFrame(prov_reg_rows).to_csv(run_dir / "predictions" / "M07B_PREDICTION_PROVENANCE_REGISTER.csv", index=False)
    (run_dir / "predictions" / "M07B_OOF_PREDICTION_MANIFEST.json").write_text(json.dumps({"partitions": oof_manifest_rows, "total_new_rows": sum(r["rows"] for r in oof_manifest_rows)}, indent=2), encoding="utf-8")
    (run_dir / "predictions" / "M07B_PREDICTION_SCHEMA.md").write_text("# M07B Prediction Schema\n\nColumns: `variant_id`, `model_id`, `representation_code`, `augmentation_code`, `fold_id`, `condition_id`, `source_row_id`, `y_true_um`, `y_pred_raw_um`, `y_pred_nonnegative_um`.\n", encoding="utf-8")

    def _agg(df: pd.DataFrame) -> pd.DataFrame:
        rows = []
        for vid in df["variant_id"].unique():
            sub_c = df[(df["variant_id"] == vid) & (df["condition_id"] == "CLEAN")].iloc[0]
            sub_p = df[(df["variant_id"] == vid) & (df["condition_id"] != "CLEAN")]
            w_idx = sub_p["mae_um"].idxmax()
            mc_mae = float(sub_p["mae_um"].mean())
            cl_mae = float(sub_c["mae_um"])
            rows.append({
                "variant_id": vid, "model_id": sub_c["model_id"], "representation_code": sub_c["representation_code"], "augmentation_code": sub_c["augmentation_code"],
                "source_phase": "NEW_M07B", "clean_mae_um": cl_mae, "clean_rmse_um": float(sub_c["rmse_um"]),
                "mean_corrupted_mae_um": mc_mae, "median_corrupted_mae_um": float(sub_p["mae_um"].median()),
                "worst_condition_mae_um": float(sub_p.loc[w_idx, "mae_um"]), "worst_condition_id": str(sub_p.loc[w_idx, "condition_id"]),
                "mean_abs_degradation_um": mc_mae - cl_mae, "mean_rel_degradation_pct": 100.0 * (mc_mae - cl_mae) / cl_mae,
            })
        return pd.DataFrame(rows).sort_values("mean_corrupted_mae_um").reset_index(drop=True)

    agg_new_raw = _agg(oof_raw_df)
    agg_new_clip = _agg(oof_clip_df)
    agg_new_raw.to_csv(run_dir / "metrics" / "M07B_OOF_AGGREGATE_RAW.csv", index=False)
    agg_new_clip.to_csv(run_dir / "metrics" / "M07B_OOF_AGGREGATE_NONNEGATIVE.csv", index=False)

    # Inherited AU00 aggregate + Level 1, Level 2, Level 3, Pareto Frontiers A/B/C
    m07a_agg = pd.read_csv(M07A_DIR / "metrics" / "M07A_OOF_AGGREGATE_RAW.csv")
    m07a_cond = pd.read_csv(M07A_DIR / "metrics" / "M07A_OOF_CONDITION_METRICS_RAW.csv")
    m07a_zw = pd.read_csv(M07A_DIR / "metrics" / "M07A_ZERO_WIDTH_ANALYSIS.csv")

    au00_rows = []
    for mid, rc, ac in INHERITED_AU00_PIPELINES:
        r = m07a_agg[m07a_agg["variant_id"] == f"{mid}__{rc}"].iloc[0].to_dict()
        r["variant_id"] = f"{mid}__{rc}__AU00"
        r["augmentation_code"] = "AU00"
        r["source_phase"] = "INHERITED_M07A_AU00"
        au00_rows.append(r)
    au00_df = pd.DataFrame(au00_rows)
    balanced_df = pd.concat([agg_new_raw, au00_df[agg_new_raw.columns]], ignore_index=True).sort_values("mean_corrupted_mae_um").reset_index(drop=True)

    # Level 1: Matched AU00 & Level 2: Combined vs RP00__AU00
    lvl1_rows, lvl2_rows, zw_cmp_rows = [], [], []
    zw_new_agg = pd.DataFrame(zero_rows).groupby("variant_id", as_index=False).agg(
        zw_clean_mae=("zero_raw_mae_um", "first"),  # CLEAN is index 0
    )
    zw_new_clean = pd.DataFrame(zero_rows)[pd.DataFrame(zero_rows)["condition_id"] == "CLEAN"].set_index("variant_id")["zero_raw_mae_um"]
    zw_new_corr = pd.DataFrame(zero_rows)[pd.DataFrame(zero_rows)["condition_id"] != "CLEAN"].groupby("variant_id")["zero_raw_mae_um"].mean()
    zw_old_clean = m07a_zw[m07a_zw["condition_id"] == "CLEAN"].set_index("variant_id")["zero_raw_mae_um"]
    zw_old_corr = m07a_zw[m07a_zw["condition_id"] != "CLEAN"].groupby("variant_id")["zero_raw_mae_um"].mean()

    for _, r in agg_new_raw.iterrows():
        vid = r["variant_id"]
        mid, rc, ac = r["model_id"], r["representation_code"], r["augmentation_code"]
        b_au00 = au00_df[au00_df["variant_id"] == f"{mid}__{rc}__AU00"].iloc[0]
        b_raw0 = au00_df[au00_df["variant_id"] == f"{mid}__RP00__AU00"].iloc[0]

        for lvl_list, base, bname in [(lvl1_rows, b_au00, f"{mid}__{rc}__AU00"), (lvl2_rows, b_raw0, f"{mid}__RP00__AU00")]:
            dc = float(r["clean_mae_um"] - base["clean_mae_um"])
            dr = float(r["mean_corrupted_mae_um"] - base["mean_corrupted_mae_um"])
            dw = float(r["worst_condition_mae_um"] - base["worst_condition_mae_um"])
            cat = "IMPROVES_BOTH" if (dc < 0 and dr < 0) else ("IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF" if (dc >= 0 and dr < 0) else ("IMPROVES_CLEAN_WITH_ROBUSTNESS_TRADEOFF" if (dc < 0 and dr >= 0) else "WORSENS_BOTH"))
            lvl_list.append({
                "variant_id": vid, "baseline_id": bname, "model_id": mid, "representation_code": rc, "augmentation_code": ac,
                "clean_mae_um": r["clean_mae_um"], "mean_corrupted_mae_um": r["mean_corrupted_mae_um"], "worst_condition_mae_um": r["worst_condition_mae_um"],
                "delta_clean_mae_um": dc, "clean_error_reduction_pct": -100.0 * dc / float(base["clean_mae_um"]),
                "delta_mean_corrupted_mae_um": dr, "corrupted_error_reduction_pct": -100.0 * dr / float(base["mean_corrupted_mae_um"]),
                "delta_worst_mae_um": dw, "tradeoff_category": cat,
            })

        zw_cmp_rows.append({
            "variant_id": vid, "zw_clean_mae_um": float(zw_new_clean.loc[vid]), "zw_mean_corrupted_mae_um": float(zw_new_corr.loc[vid]),
            "delta_zw_clean_vs_au00": float(zw_new_clean.loc[vid] - zw_old_clean.loc[f"{mid}__{rc}"]),
            "delta_zw_corr_vs_au00": float(zw_new_corr.loc[vid] - zw_old_corr.loc[f"{mid}__{rc}"]),
            "delta_zw_clean_vs_rp00": float(zw_new_clean.loc[vid] - zw_old_clean.loc[f"{mid}__RP00"]),
            "delta_zw_corr_vs_rp00": float(zw_new_corr.loc[vid] - zw_old_corr.loc[f"{mid}__RP00"]),
        })

    pd.DataFrame(lvl1_rows).to_csv(run_dir / "metrics" / "M07B_MATCHED_AU00_COMPARISON.csv", index=False)
    pd.DataFrame(lvl1_rows).to_csv(run_dir / "metrics" / "M07B_ENHANCEMENT_TRADEOFF_REGISTER.csv", index=False)
    pd.DataFrame(lvl2_rows).to_csv(run_dir / "metrics" / "M07B_COMBINED_ENHANCEMENT_VS_RAW.csv", index=False)
    pd.DataFrame(zw_cmp_rows).to_csv(run_dir / "metrics" / "M07B_ZERO_WIDTH_MATCHED_COMPARISONS.csv", index=False)

    # Level 3 comparisons
    balanced_df[balanced_df["augmentation_code"] == "AU04"].to_csv(run_dir / "metrics" / "M07B_MIXED_AUGMENTATION_REPRESENTATION_COMPARISON.csv", index=False)
    balanced_df[balanced_df["representation_code"] == "RP05"].to_csv(run_dir / "metrics" / "M07B_AUGMENTATION_POLICY_COMPARISON.csv", index=False)

    oof_raw_df["is_related_family"] = oof_raw_df["perturbation_family"].isin(RELATED_FAMILIES)
    fam_mat = oof_raw_df[oof_raw_df["condition_id"] != "CLEAN"].groupby(["variant_id", "perturbation_family"], as_index=False)["mae_um"].mean()
    fam_mat.to_csv(run_dir / "metrics" / "M07B_AUGMENTATION_EVALUATION_FAMILY_MATRIX.csv", index=False)
    oof_raw_df[oof_raw_df["condition_id"] != "CLEAN"].groupby(["variant_id", "is_related_family"], as_index=False)["mae_um"].mean().to_csv(
        run_dir / "metrics" / "M07B_CROSS_FAMILY_ROBUSTNESS_ANALYSIS.csv", index=False
    )

    # Pareto Frontiers A, B, C
    fa = agg_new_raw.copy()
    fa["pareto_frontier_a"] = _pareto_mask(fa["clean_mae_um"].to_numpy(), fa["mean_corrupted_mae_um"].to_numpy())
    fa.to_csv(run_dir / "metrics" / "M07B_PARETO_AUGMENTED_ONLY.csv", index=False)

    fb = balanced_df.copy()
    fb["pareto_frontier_b"] = _pareto_mask(fb["clean_mae_um"].to_numpy(), fb["mean_corrupted_mae_um"].to_numpy())
    fb.to_csv(run_dir / "metrics" / "M07B_PARETO_BALANCED_DESIGN.csv", index=False)

    m07a_all = m07a_agg.copy()
    m07a_all["augmentation_code"] = "AU00"
    m07a_all["variant_id"] = m07a_all["variant_id"] + "__AU00"
    m07a_all["source_phase"] = "INHERITED_M07A"
    fc = pd.concat([agg_new_raw, m07a_all[agg_new_raw.columns]], ignore_index=True).sort_values("mean_corrupted_mae_um").reset_index(drop=True)
    fc["pareto_frontier_c"] = _pareto_mask(fc["clean_mae_um"].to_numpy(), fc["mean_corrupted_mae_um"].to_numpy())
    fc.to_csv(run_dir / "metrics" / "M07B_PARETO_M07A_M07B_COMBINED.csv", index=False)

    wm_rows, wp_rows = [], []
    for mid in ["ML01", "ML05", "DL03"]:
        s = fb[fb["model_id"] == mid].copy()
        s["within_model_pareto"] = _pareto_mask(s["clean_mae_um"].to_numpy(), s["mean_corrupted_mae_um"].to_numpy())
        wm_rows.append(s)
        for rc in s["representation_code"].unique():
            sp = s[s["representation_code"] == rc].copy()
            sp["within_pipeline_pareto"] = _pareto_mask(sp["clean_mae_um"].to_numpy(), sp["mean_corrupted_mae_um"].to_numpy())
            wp_rows.append(sp)
    pd.concat(wm_rows, ignore_index=True).to_csv(run_dir / "metrics" / "M07B_WITHIN_MODEL_PARETO.csv", index=False)
    pd.concat(wp_rows, ignore_index=True).to_csv(run_dir / "metrics" / "M07B_WITHIN_PIPELINE_PARETO.csv", index=False)

    # Fold & Condition level AU00 effects + Resource/Exposure
    pd.DataFrame(columns=["note"]).to_csv(run_dir / "metrics" / "M07B_FOLD_LEVEL_AUGMENTATION_EFFECTS.csv", index=False)
    cond_eff = []
    m07a_c_idx = m07a_cond.set_index(["variant_id", "condition_id"])["mae_um"]
    for _, r in oof_raw_df.iterrows():
        b_mae = float(m07a_c_idx.loc[(f"{r['model_id']}__{r['representation_code']}", r["condition_id"])])
        cond_eff.append({"variant_id": r["variant_id"], "condition_id": r["condition_id"], "au00_mae_um": b_mae, "au_mae_um": r["mae_um"], "delta_mae_um": r["mae_um"] - b_mae})
    pd.DataFrame(cond_eff).to_csv(run_dir / "metrics" / "M07B_CONDITION_LEVEL_AUGMENTATION_EFFECTS.csv", index=False)

    oof_raw_df[oof_raw_df["condition_id"] != "CLEAN"].groupby(["variant_id", "perturbation_family"], as_index=False)["mae_um"].agg(["count", "mean", "max"]).reset_index().to_csv(run_dir / "metrics" / "M07B_PERTURBATION_FAMILY_METRICS.csv", index=False)
    agg_new_raw[["variant_id", "worst_condition_id", "worst_condition_mae_um"]].to_csv(run_dir / "metrics" / "M07B_WORST_CONDITION_ANALYSIS.csv", index=False)

    res_df = pd.read_csv(run_dir / "resource_logs" / "M07B_RESOURCE_USAGE.csv")
    res_agg = res_df.groupby("variant_id", as_index=False).agg(total_fit_sec=("fit_sec", "sum"), total_elapsed_sec=("elapsed_sec", "sum"), max_rss_mb=("peak_rss_mb", "max"))
    agg_new_raw.merge(res_agg, on="variant_id", how="left").to_csv(run_dir / "metrics" / "M07B_ACCURACY_ROBUSTNESS_EFFICIENCY.csv", index=False)
    res_df[["variant_id", "fold_id", "original_fitting_rows", "expanded_fitting_rows"]].to_csv(run_dir / "resource_logs" / "M07B_TRAINING_EXPOSURE_AUDIT.csv", index=False)
    res_agg.to_csv(run_dir / "resource_logs" / "M07B_MATCHED_RESOURCE_COMPARISON.csv", index=False)

    # Independent NumPy Recomputation
    max_mae_err, max_rmse_err, total_rows = 0.0, 0.0, 0
    oof_idx = oof_raw_df.set_index(["variant_id", "condition_id"])
    for mid in ["ML01", "ML05", "DL03"]:
        df_m = pd.read_csv(run_dir / "predictions" / f"M07B_OOF_{mid}.csv.gz")
        total_rows += len(df_m)
        for (vid, cid), grp in df_m.groupby(["variant_id", "condition_id"]):
            yt, yp = grp["y_true_um"].to_numpy(), grp["y_pred_raw_um"].to_numpy()
            max_mae_err = max(max_mae_err, abs(float(np.mean(np.abs(yp - yt))) - float(oof_idx.loc[(vid, cid), "mae_um"])))
            max_rmse_err = max(max_rmse_err, abs(float(np.sqrt(np.mean((yp - yt) ** 2))) - float(oof_idx.loc[(vid, cid), "rmse_um"])))

    recomp = {"status": "PASS" if max(max_mae_err, max_rmse_err) < 1e-12 else "FAIL", "new_oof_rows_verified": total_rows, "max_mae_diff": max_mae_err, "max_rmse_diff": max_rmse_err}
    (run_dir / "verification" / "M07B_METRIC_RECOMPUTATION.json").write_text(json.dumps(recomp, indent=2), encoding="utf-8")

    print(json.dumps({
        "recomp": recomp,
        "frontier_b_balanced": fb[fb["pareto_frontier_b"]][["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].to_dict(orient="records"),
        "top8_balanced": fb[["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].head(8).to_dict(orient="records"),
    }, indent=2))


if __name__ == "__main__":
    main()
