"""Run 22 (M07D) Scoring: Pool 1,453,704 rows, compute attribution contrasts, 3 Pareto frontiers & independent NumPy recomputation."""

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

from scripts.run_m07cr_score_and_pareto import compute_agreement, compute_basic_metrics, pareto_flags

M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07CR_DIR = ROOT / "reports" / "runs" / "M07CR_20261201_161551_DESKTOP-CQB09OU"
M07D_DIR = sorted((ROOT / "reports" / "runs").glob("M07D_*"))[-1]
RAW_CSV = ROOT / "data" / "raw" / "krkCMd_table.csv"

METRICS_DIR = M07D_DIR / "metrics"
PRED_DIR = M07D_DIR / "predictions"
VERIF_DIR = M07D_DIR / "verification"
METRICS_DIR.mkdir(parents=True, exist_ok=True)
VERIF_DIR.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def main() -> None:
    fold_files = sorted(p for p in PRED_DIR.glob("*__fold_*.csv.gz") if "__raw" not in p.name)
    dfs = [pd.read_csv(p) for p in fold_files]
    all_df = pd.concat(dfs, ignore_index=True)

    pooled_path = PRED_DIR / "M07D_OOF_CONTROLS.csv.gz"
    all_df.to_csv(pooled_path, index=False, compression="gzip")

    (PRED_DIR / "M07D_PREDICTION_SCHEMA.md").write_text(
        f"# M07D Prediction Schema\n\nColumns: `{', '.join(all_df.columns)}`\nTotal rows: `{len(all_df):,}`\n",
        encoding="utf-8",
    )
    pd.DataFrame([{"file": p.name, "rows": len(d), "sha256": sha256_file(p)} for p, d in zip(fold_files, dfs)]).to_csv(
        PRED_DIR / "M07D_FOLD_PREDICTION_MANIFEST.csv", index=False
    )
    (PRED_DIR / "M07D_OOF_PREDICTION_MANIFEST.json").write_text(
        json.dumps({"pooled_file": pooled_path.name, "rows": len(all_df), "sha256": sha256_file(pooled_path)}, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([{"file": pooled_path.name, "rows": len(all_df), "unique_variants": int(all_df["variant_id"].nunique()), "unique_conditions": int(all_df["condition_id"].nunique())}]).to_csv(
        PRED_DIR / "M07D_PREDICTION_PROVENANCE_REGISTER.csv", index=False
    )

    # Pooled condition & aggregate metrics
    cond_rows, agr_rows, tol_rows, cons_rows, zw_rows, pw_rows = [], [], [], [], [], []
    for vid, vgrp in all_df.groupby("variant_id"):
        clean_sub = vgrp[vgrp["condition_id"] == "CLEAN"].sort_values("source_row_id")
        clean_raw = clean_sub["y_pred_raw_um"].to_numpy(dtype=np.float64)
        clean_ae = np.abs(clean_raw - clean_sub["y_true_um"].to_numpy(dtype=np.float64))
        clean_hits = {t: float(np.mean(clean_ae <= t)) for t in [5, 10, 20, 50]}

        for cid, grp in vgrp.groupby("condition_id"):
            gs = grp.sort_values("source_row_id")
            yt = gs["y_true_um"].to_numpy(dtype=np.float64)
            yr = gs["y_pred_raw_um"].to_numpy(dtype=np.float64)
            yn = gs["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            mr = compute_basic_metrics(yt, yr)
            mn = compute_basic_metrics(yt, yn)
            cond_rows.append({"variant_id": vid, "condition_id": cid, **mr, "nonneg_mae_um": mn["mae_um"], "nonneg_rmse_um": mn["rmse_um"]})
            agr_rows.append({"variant_id": vid, "condition_id": cid, **compute_agreement(yt, yr)})
            ae = np.abs(yr - yt)
            te = {"variant_id": vid, "condition_id": cid}
            for t in [5, 10, 20, 50]:
                hr = float(np.mean(ae <= t))
                te[f"within_{t}um_rate"] = hr
                te[f"within_{t}um_retention_pct"] = (100.0 * hr / clean_hits[t]) if clean_hits[t] > 0 else float("nan")
            tol_rows.append(te)
            diff_c = yr - clean_raw
            cons_rows.append({"variant_id": vid, "condition_id": cid, "raw_mad_change_um": float(np.mean(np.abs(diff_c))), "raw_rms_change_um": float(np.sqrt(np.mean(diff_c ** 2)))})

            z = gs[gs["y_true_um"] == 0]
            p = gs[gs["y_true_um"] > 0]
            zr = z["y_pred_raw_um"].to_numpy(dtype=np.float64)
            zn = z["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            zw_rows.append({"variant_id": vid, "condition_id": cid, "n_zero_rows": len(z), "zero_raw_mae_um": float(np.mean(np.abs(zr))), "zero_clipped_mae_um": float(np.mean(zn))})
            pt = p["y_true_um"].to_numpy(dtype=np.float64)
            pr = p["y_pred_raw_um"].to_numpy(dtype=np.float64)
            pw_rows.append({"variant_id": vid, "condition_id": cid, "n_pos_rows": len(p), "pos_raw_mae_um": float(np.mean(np.abs(pr - pt)))})

    cond_df = pd.DataFrame(cond_rows)
    zw_df = pd.DataFrame(zw_rows)
    pw_df = pd.DataFrame(pw_rows)
    cond_df.to_csv(METRICS_DIR / "M07D_POOLED_CONDITION_METRICS.csv", index=False)
    pd.DataFrame(agr_rows).to_csv(METRICS_DIR / "M07D_MEASUREMENT_AGREEMENT.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(METRICS_DIR / "M07D_TOLERANCE_RETENTION.csv", index=False)
    pd.DataFrame(cons_rows).to_csv(METRICS_DIR / "M07D_PREDICTION_CONSISTENCY.csv", index=False)
    zw_df.to_csv(METRICS_DIR / "M07D_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pw_df.to_csv(METRICS_DIR / "M07D_POSITIVE_WIDTH_ANALYSIS.csv", index=False)

    agg_rows = []
    for vid, grp in cond_df.groupby("variant_id"):
        cl = grp[grp["condition_id"] == "CLEAN"].iloc[0]
        co = grp[grp["condition_id"] != "CLEAN"]
        worst = co.sort_values("mae_um", ascending=False).iloc[0]
        zw_c = float(zw_df[(zw_df["variant_id"] == vid) & (zw_df["condition_id"] != "CLEAN")]["zero_raw_mae_um"].mean())
        pw_c = float(pw_df[(pw_df["variant_id"] == vid) & (pw_df["condition_id"] != "CLEAN")]["pos_raw_mae_um"].mean())
        agg_rows.append({
            "variant_id": vid, "source_phase": "NEW_M07D",
            "clean_mae_um": float(cl["mae_um"]), "clean_rmse_um": float(cl["rmse_um"]),
            "mean_corrupted_mae_um": float(co["mae_um"].mean()),
            "worst_condition_mae_um": float(worst["mae_um"]), "worst_condition_id": str(worst["condition_id"]),
            "zw_mean_corrupted_mae_um": zw_c, "pw_mean_corrupted_mae_um": pw_c,
        })
    agg_df = pd.DataFrame(agg_rows).sort_values("mean_corrupted_mae_um").reset_index(drop=True)
    agg_df.to_csv(METRICS_DIR / "M07D_VARIANT_AGGREGATE_METRICS.csv", index=False)

    # Subgroup metrics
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
                "clean_mae_um": float(np.mean(np.abs(cl["y_pred_raw_um"] - cl["y_true_um"]))),
                "mean_corrupted_mae_um": float(np.mean(np.abs(co["y_pred_raw_um"] - co["y_true_um"]))),
            })
    pd.DataFrame(sub_rows).to_csv(METRICS_DIR / "M07D_SUBGROUP_METRICS.csv", index=False)

    # Build lookup combining M07A/B + M07CR + M07D for exact controlled contrasts A-E
    fc_m7b = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_M07A_M07B_COMBINED.csv")
    zw_m7b = pd.read_csv(M07B_DIR / "metrics" / "M07B_ZERO_WIDTH_ANALYSIS.csv")
    zw_m7b_c = zw_m7b[zw_m7b["condition_id"] != "CLEAN"].groupby("variant_id")["zero_raw_mae_um"].mean().to_dict()
    agg_cr = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_OOF_AGGREGATE_RAW.csv")
    zw_cr = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_ZERO_WIDTH_ANALYSIS.csv")
    zw_cr_c = zw_cr[zw_cr["condition_id"] != "CLEAN"].groupby("variant_id")["zero_raw_mae_um"].mean().to_dict()

    lookup = {}
    for _, r in fc_m7b.iterrows():
        vid = r["variant_id"]
        lookup[vid] = {"clean": float(r["clean_mae_um"]), "corr": float(r["mean_corrupted_mae_um"]), "worst": float(r["worst_condition_mae_um"]), "zw_corr": float(zw_m7b_c.get(vid, np.nan)), "phase": r["source_phase"]}
    for _, r in agg_cr.iterrows():
        vid = r["variant_id"]
        lookup[vid] = {"clean": float(r["clean_mae_um"]), "corr": float(r["mean_corrupted_mae_um"]), "worst": float(r["worst_condition_mae_um"]), "zw_corr": float(zw_cr_c[vid]), "phase": r["source_phase"]}
    for _, r in agg_df.iterrows():
        vid = r["variant_id"]
        lookup[vid] = {"clean": float(r["clean_mae_um"]), "corr": float(r["mean_corrupted_mae_um"]), "worst": float(r["worst_condition_mae_um"]), "zw_corr": float(r["zw_mean_corrupted_mae_um"]), "phase": "NEW_M07D"}

    families = [
        ("AB01_ML01_RP05", "ML01__RP05__AU00", "ML01__RP05__CD01", "ML01__RP05__AU04", None),
        ("AB02_ML05_RP05", "ML05__RP05__AU00", "ML05__RP05__CD01", "ML05__RP05__AU04", None),
        ("AB03_DL03_RP05", "DL03__RP05__AU00", "DL03__RP05__CD01", "DL03__RP05__AU04", None),
        ("AB04_HY03_SINGLE", "HY03-V01", "HY03_SINGLE_RAW__CD01", "HY03-V02", "HY03_SINGLE_RAW__AU04_UM01"),
        ("AB05_HY03_DUAL", "HY03-V04", "HY03_DUAL_CONCAT__CD01", "HY03-V05", "HY03_DUAL_CONCAT__AU04_UM01"),
    ]

    cd_rows, div_rows, tot_rows, dec_rows, um_rows, dur_rows, all_ctrl = [], [], [], [], [], [], []
    for fam, v_au00, v_cd01, v_au04, v_um in families:
        def diff_row(ctype, cand, base):
            c, b = lookup[cand], lookup[base]
            return {
                "pipeline_family": fam, "comparison_type": ctype, "candidate": cand, "baseline": base,
                "clean_cand": c["clean"], "clean_base": b["clean"], "delta_clean_mae_um": c["clean"] - b["clean"],
                "corr_cand": c["corr"], "corr_base": b["corr"], "delta_corr_mae_um": c["corr"] - b["corr"],
                "delta_worst_mae_um": c["worst"] - b["worst"], "delta_zw_corr_mae_um": c["zw_corr"] - b["zw_corr"],
            }
        r_cd = diff_row("A_CD01_vs_AU00", v_cd01, v_au00)
        r_div = diff_row("B_AU04_vs_CD01", v_au04, v_cd01)
        r_tot = diff_row("C_AU04_vs_AU00", v_au04, v_au00)
        cd_rows.append(r_cd); div_rows.append(r_div); tot_rows.append(r_tot)
        all_ctrl.extend([r_cd, r_div, r_tot])
        dec_rows.append({
            "pipeline_family": fam,
            "total_delta_clean": r_tot["delta_clean_mae_um"],
            "cd01_plus_div_clean": r_cd["delta_clean_mae_um"] + r_div["delta_clean_mae_um"],
            "decomp_err_clean": abs(r_tot["delta_clean_mae_um"] - (r_cd["delta_clean_mae_um"] + r_div["delta_clean_mae_um"])),
            "total_delta_corr": r_tot["delta_corr_mae_um"],
            "cd01_plus_div_corr": r_cd["delta_corr_mae_um"] + r_div["delta_corr_mae_um"],
            "decomp_err_corr": abs(r_tot["delta_corr_mae_um"] - (r_cd["delta_corr_mae_um"] + r_div["delta_corr_mae_um"])),
        })
        if v_um is not None:
            r_um = diff_row("D_AU04_UM01_vs_AU00", v_um, v_au00)
            r_dur = diff_row("E_AU04_vs_AU04_UM01", v_au04, v_um)
            um_rows.append(r_um); dur_rows.append(r_dur)
            all_ctrl.extend([r_um, r_dur])

    pd.DataFrame(cd_rows).to_csv(METRICS_DIR / "M07D_CLEAN_DUPLICATION_COMPARISONS.csv", index=False)
    pd.DataFrame(div_rows).to_csv(METRICS_DIR / "M07D_AUGMENTATION_DIVERSITY_COMPARISONS.csv", index=False)
    pd.DataFrame(tot_rows).to_csv(METRICS_DIR / "M07D_TOTAL_INTERVENTION_COMPARISONS.csv", index=False)
    pd.DataFrame(dec_rows).to_csv(METRICS_DIR / "M07D_CONTRAST_DECOMPOSITION.csv", index=False)
    pd.DataFrame(um_rows).to_csv(METRICS_DIR / "M07D_UPDATE_MATCHED_COMPARISONS.csv", index=False)
    pd.DataFrame(dur_rows).to_csv(METRICS_DIR / "M07D_AU04_DURATION_COMPARISONS.csv", index=False)
    pd.DataFrame(all_ctrl).to_csv(METRICS_DIR / "M07D_CONTROLLED_ABLATION_COMPARISONS.csv", index=False)

    # 3 Pareto Frontiers
    fa = agg_df[["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].copy()
    fa["pareto_frontier_a"] = pareto_flags(fa)
    fa.to_csv(METRICS_DIR / "M07D_PARETO_FRONTIER_A.csv", index=False)

    ab_ids = []
    for _, a0, c1, a4, um in families:
        ab_ids.extend([a0, c1, a4] + ([um] if um else []))
    fb = pd.DataFrame([{"variant_id": vid, "source_phase": lookup[vid]["phase"], "clean_mae_um": lookup[vid]["clean"], "mean_corrupted_mae_um": lookup[vid]["corr"], "worst_condition_mae_um": lookup[vid]["worst"]} for vid in ab_ids])
    fb["pareto_frontier_b"] = pareto_flags(fb)
    fb.to_csv(METRICS_DIR / "M07D_PARETO_FRONTIER_B.csv", index=False)

    fc_cr = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_COMBINED_M07A_M07B_M07C_PARETO.csv")[["variant_id", "source_phase", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]]
    fc = pd.concat([fc_cr, fa.drop(columns=["pareto_frontier_a"])], ignore_index=True)
    fc["pareto_frontier_c"] = pareto_flags(fc)
    fc.to_csv(METRICS_DIR / "M07D_PARETO_FRONTIER_C.csv", index=False)

    # Resource comparison & training exposure
    res_d = pd.read_csv(M07D_DIR / "resource_logs" / "M07D_RESOURCE_USAGE.csv")
    res_d.to_csv(METRICS_DIR / "M07D_RESOURCE_COMPARISON.csv", index=False)
    pd.read_csv(M07D_DIR / "schedule_audit" / "M07D_NEURAL_EXPECTED_UPDATE_COUNTS.csv").to_csv(
        METRICS_DIR / "M07D_TRAINING_EXPOSURE_AUDIT.csv", index=False
    )

    # Independent NumPy recomputation
    max_mae_d, max_rmse_d = 0.0, 0.0
    for (vid, cid), grp in all_df.groupby(["variant_id", "condition_id"]):
        yt = grp["y_true_um"].to_numpy(dtype=np.float64)
        yr = grp["y_pred_raw_um"].to_numpy(dtype=np.float64)
        mae = float(np.sum(np.abs(yt - yr)) / len(yt))
        rmse = float(np.sqrt(np.sum((yt - yr) ** 2) / len(yt)))
        ref = cond_df[(cond_df["variant_id"] == vid) & (cond_df["condition_id"] == cid)].iloc[0]
        max_mae_d = max(max_mae_d, abs(mae - float(ref["mae_um"])))
        max_rmse_d = max(max_rmse_d, abs(rmse - float(ref["rmse_um"])))
    recomp = {
        "status": "PASS" if (len(all_df) == 1453704 and max_mae_d < 1e-12 and max_rmse_d < 1e-12) else "FAIL",
        "total_new_rows": len(all_df),
        "max_mae_diff_um": max_mae_d,
        "max_rmse_diff_um": max_rmse_d,
        "max_decomp_err_clean": float(pd.DataFrame(dec_rows)["decomp_err_clean"].max()),
        "max_decomp_err_corr": float(pd.DataFrame(dec_rows)["decomp_err_corr"].max()),
    }
    (VERIF_DIR / "M07D_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(json.dumps(recomp, indent=2), encoding="utf-8")

    print(json.dumps({
        "recomp": recomp,
        "m07d_summary": agg_df[["variant_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um", "zw_mean_corrupted_mae_um"]].to_dict(orient="records"),
        "contrasts_cd01": cd_rows,
        "contrasts_div": div_rows,
        "contrasts_um": um_rows,
    }, indent=2))


if __name__ == "__main__":
    main()
