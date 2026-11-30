"""
scripts/generate_m06_figures.py

Generate publication-oriented PNG (and SVG for key summary figures) directly
from saved M06 CSVs and deterministic profile examples.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M06_*"))[-1]
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 200, "font.size": 9})

    agg_raw = pd.read_csv(run_dir / "metrics" / "M06_FULL_SWEEP_AGGREGATE_RAW.csv")
    agg_clip = pd.read_csv(run_dir / "metrics" / "M06_FULL_SWEEP_AGGREGATE_NONNEGATIVE.csv")
    cond_raw = pd.read_csv(run_dir / "metrics" / "M06_CONDITION_METRICS_RAW.csv")
    deg_raw = pd.read_csv(run_dir / "metrics" / "M06_DEGRADATION_METRICS_RAW.csv")
    fam_df = pd.read_csv(run_dir / "metrics" / "M06_PERTURBATION_FAMILY_METRICS.csv")
    agree_df = pd.read_csv(run_dir / "metrics" / "M06_MEASUREMENT_AGREEMENT.csv")
    tol_df = pd.read_csv(run_dir / "metrics" / "M06_ANALYTICAL_TOLERANCE_RETENTION.csv")
    neg_df = pd.read_csv(run_dir / "metrics" / "M06_NEGATIVE_PREDICTION_ANALYSIS.csv")
    sub_df = pd.read_csv(run_dir / "metrics" / "M06_SUBGROUP_METRICS.csv")
    zero_df = pd.read_csv(run_dir / "metrics" / "M06_ZERO_WIDTH_ROBUSTNESS.csv")
    diag_df = pd.read_csv(run_dir / "perturbation_audit" / "M06_CORRUPTION_DIAGNOSTICS.csv")
    eff_df = pd.read_csv(run_dir / "metrics" / "M06_ACCURACY_ROBUSTNESS_EFFICIENCY.csv")
    matched_df = pd.read_csv(run_dir / "metrics" / "M06_MATCHED_TARGETED_CONDITION_COMPARISON.csv")
    readiness_df = pd.read_csv(run_dir / "artifact_readiness" / "M06_MODEL_ARTIFACT_READINESS.csv")
    val_df = pd.read_csv(run_dir / "splits" / "M06_VALIDATION_MANIFEST.csv")

    # 1. Deterministic profile examples (first zero-width & first positive-width >= 100 um)
    X_clean = np.load(run_dir / "authorized_corruptions" / "CLEAN.npz")["X"]
    z_idx = int(val_df.index[val_df["MANwidth"] == 0.0][0])
    p_idx = int(val_df.index[val_df["MANwidth"] >= 100.0][0])
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
    for ax, idx, title in [
        (axes[0], z_idx, f"Zero-Width Example (row_id={val_df.loc[z_idx, 'source_row_id']}, MANwidth=0 um)"),
        (axes[1], p_idx, f"Positive-Width Example (row_id={val_df.loc[p_idx, 'source_row_id']}, MANwidth={val_df.loc[p_idx, 'MANwidth']:.1f} um)"),
    ]:
        ax.plot(X_clean[idx], label="CLEAN", lw=1.6, color="black")
        for cid, col in [("P02_bright_p20", "#1f77b4"), ("P10_contrast_06", "#d62728"), ("P06_gnoise_10", "#2ca02c"), ("P16_combined", "#9467bd")]:
            Xc = np.load(run_dir / "authorized_corruptions" / f"{cid}.npz")["X"]
            ax.plot(Xc[idx], label=cid, lw=1.0, alpha=0.85, color=col)
        ax.set_title(title)
        ax.set_xlabel("Spatial Profile Index (x1..x501)")
        ax.set_ylim(-5, 260)
        ax.grid(alpha=0.25)
    axes[0].set_ylabel("Brightness Intensity [0..255]")
    axes[1].legend(fontsize=7, loc="lower right")
    fig.suptitle("Deterministic Validation Brightness-Profile Perturbation Examples (n_features=501)")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig01_perturbation_profile_examples.png")
    plt.close(fig)

    # 2. Perturbation diagnostics
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    d_ord = diag_df.sort_values("rms_profile_change", ascending=True)
    axes[0].barh(d_ord["condition_id"], d_ord["rms_profile_change"], color="#4c78a8")
    axes[0].set_xlabel("RMS Intensity Change (0..255 scale)")
    axes[0].set_title("Perturbation Magnitude (n=3,060 profiles)")
    axes[1].barh(d_ord["condition_id"], d_ord["frac_output_zero"] * 100.0, label="Output == 0 (%)", color="#e45756")
    axes[1].barh(d_ord["condition_id"], d_ord["frac_output_255"] * 100.0, left=d_ord["frac_output_zero"] * 100.0, label="Output == 255 (%)", color="#f58518")
    axes[1].set_xlabel("Boundary Saturation (%)")
    axes[1].set_title("Intensity Boundary Saturation [0, 255]")
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(fig_dir / "fig02_perturbation_magnitude_diagnostics.png")
    plt.close(fig)

    # 3. Clean vs Mean Corrupted & Worst MAE Leaderboard
    fig, ax = plt.subplots(figsize=(10, 5.5))
    df3 = agg_raw.sort_values("mean_corrupted_mae_um", ascending=True)
    y = np.arange(len(df3))
    h = 0.26
    ax.barh(y - h, df3["clean_mae_um"], height=h, label="Clean Raw MAE", color="#2b8cbe")
    ax.barh(y, df3["mean_corrupted_mae_um"], height=h, label="Mean Corrupted MAE (16 conds)", color="#e6550d")
    ax.barh(y + h, df3["worst_condition_mae_um"], height=h, label="Worst-Condition MAE", color="#a63603", alpha=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{r['model_id']} ({r['model_name']})" for _, r in df3.iterrows()])
    ax.set_xlabel("Raw MAE (um) [n=3,060]")
    ax.set_title("M06 Full-Sweep Predictive Accuracy & Robustness Leaderboard (13 Complete Models)")
    ax.legend()
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig03_clean_vs_mean_corrupted_leaderboard.png")
    fig.savefig(fig_dir / "fig03_clean_vs_mean_corrupted_leaderboard.svg")
    plt.close(fig)

    # 4. Corrupted MAE Heatmap
    model_order = agg_raw["model_id"].tolist()
    cond_order = diag_df["condition_id"].tolist()
    piv_mae = deg_raw.pivot(index="model_id", columns="condition_id", values="corrupted_mae_um").loc[model_order, cond_order]
    fig, ax = plt.subplots(figsize=(13, 5.8))
    im = ax.imshow(piv_mae.values, aspect="auto", cmap="YlOrRd", vmin=14, vmax=150)
    ax.set_xticks(range(len(cond_order)))
    ax.set_xticklabels(cond_order, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(len(model_order)))
    ax.set_yticklabels(model_order)
    for i in range(len(model_order)):
        for j in range(len(cond_order)):
            val = piv_mae.values[i, j]
            ax.text(j, i, f"{val:.1f}", ha="center", va="center", fontsize=6.5, color="white" if val > 95 else "black")
    fig.colorbar(im, ax=ax, label="Raw Corrupted MAE (um)")
    ax.set_title("Model x Condition Raw MAE (um) Across All 16 Registered Perturbations (n=3,060)")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig04_corrupted_mae_heatmap.png")
    fig.savefig(fig_dir / "fig04_corrupted_mae_heatmap.svg")
    plt.close(fig)

    # 5. Abs & Rel Degradation Heatmaps
    piv_abs = deg_raw.pivot(index="model_id", columns="condition_id", values="abs_degradation_um").loc[model_order, cond_order]
    piv_rel = deg_raw.pivot(index="model_id", columns="condition_id", values="rel_degradation_pct").loc[model_order, cond_order]
    fig, axes = plt.subplots(2, 1, figsize=(13, 9.5), sharex=True)
    im1 = axes[0].imshow(piv_abs.values, aspect="auto", cmap="RdYlBu_r", vmin=-15, vmax=120)
    axes[0].set_yticks(range(len(model_order)))
    axes[0].set_yticklabels(model_order)
    axes[0].set_title("Absolute MAE Degradation (Corrupted - Clean, um)")
    fig.colorbar(im1, ax=axes[0])
    im2 = axes[1].imshow(piv_rel.values, aspect="auto", cmap="RdYlBu_r", vmin=-30, vmax=600)
    axes[1].set_yticks(range(len(model_order)))
    axes[1].set_yticklabels(model_order)
    axes[1].set_xticks(range(len(cond_order)))
    axes[1].set_xticklabels(cond_order, rotation=45, ha="right", fontsize=8)
    axes[1].set_title("Relative MAE Degradation (% vs Clean)")
    fig.colorbar(im2, ax=axes[1])
    fig.tight_layout()
    fig.savefig(fig_dir / "fig05_abs_and_rel_degradation_heatmaps.png")
    plt.close(fig)

    # 6. Family comparison & sensitivity curves
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    top_m = ["DL04", "ML05", "ML02", "ML01", "DL05", "FM03", "DL03", "SG06"]
    piv_fam = fam_df[fam_df["model_id"].isin(top_m)].pivot(index="perturbation_family", columns="model_id", values="mean_corrupted_mae_um")[top_m]
    piv_fam.plot(kind="bar", ax=axes[0], width=0.8)
    axes[0].set_ylabel("Mean Corrupted MAE (um)")
    axes[0].set_title("Perturbation-Family Mean MAE (Selected Models)")
    axes[0].tick_params(axis="x", rotation=35)
    axes[0].legend(fontsize=7, ncol=2)

    bright_conds = ["P08_bright_m40", "P01_bright_m20", "CLEAN", "P02_bright_p20", "P09_bright_p40"]
    bright_x = [-40, -20, 0, 20, 40]
    for mid in ["DL04", "ML05", "ML01", "FM03", "DL05", "SG06"]:
        ys = [float(cond_raw[(cond_raw["model_id"] == mid) & (cond_raw["condition_id"] == c)]["mae_um"].iloc[0]) for c in bright_conds]
        axes[1].plot(bright_x, ys, marker="o", label=mid)
    axes[1].set_xlabel("Brightness Shift Delta (intensity units)")
    axes[1].set_ylabel("Raw MAE (um)")
    axes[1].set_title("Brightness-Shift Sensitivity Curve")
    axes[1].grid(alpha=0.25)
    axes[1].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig06_perturbation_family_sensitivity.png")
    plt.close(fig)

    # 7. Clean vs Mean Corrupted Scatter + Rank Changes
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sub_no_rf01 = agg_raw[agg_raw["model_id"] != "RF01"]
    axes[0].scatter(sub_no_rf01["clean_mae_um"], sub_no_rf01["mean_corrupted_mae_um"], s=65, color="#1f77b4")
    for _, r in sub_no_rf01.iterrows():
        axes[0].annotate(r["model_id"], (r["clean_mae_um"] + 0.5, r["mean_corrupted_mae_um"] + 0.5), fontsize=8)
    axes[0].set_xlabel("Clean Raw MAE (um)")
    axes[0].set_ylabel("Mean Corrupted Raw MAE (um)")
    axes[0].set_title("Clean vs Mean Corrupted MAE (excl. RF01 Dummy)")
    axes[0].grid(alpha=0.25)

    rk_df = agg_raw.copy()
    rk_df["clean_rank"] = rk_df["clean_mae_um"].rank(method="min").astype(int)
    for _, r in rk_df.iterrows():
        axes[1].plot([0, 1], [r["clean_rank"], r["rank_mean_corrupted_mae"]], marker="o")
        axes[1].text(-0.04, r["clean_rank"], f"{r['model_id']} (#{r['clean_rank']})", ha="right", va="center", fontsize=8)
        axes[1].text(1.04, r["rank_mean_corrupted_mae"], f"#{r['rank_mean_corrupted_mae']} {r['model_id']}", ha="left", va="center", fontsize=8)
    axes[1].set_xlim(-0.35, 1.35)
    axes[1].set_xticks([0, 1])
    axes[1].set_xticklabels(["Clean Rank", "Mean Corrupted Rank"])
    axes[1].invert_yaxis()
    axes[1].set_title("Clean-to-Corrupted Rank Shifts")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig07_clean_vs_corrupted_scatter_and_ranks.png")
    plt.close(fig)

    # 8. Reliability: CCC, +-20 um retention, Negative prediction rate
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    ccc_mean = agree_df[agree_df["condition_id"] != "CLEAN"].groupby("model_id")["lins_ccc"].mean().reindex(model_order)
    ccc_clean = agree_df[agree_df["condition_id"] == "CLEAN"].set_index("model_id")["lins_ccc"].reindex(model_order)
    axes[0].barh(model_order, ccc_clean, alpha=0.4, label="Clean CCC")
    axes[0].barh(model_order, ccc_mean, alpha=0.85, label="Mean Corrupted CCC")
    axes[0].set_title("Lin's CCC: Clean vs Corrupted")
    axes[0].legend(fontsize=7)

    ret20 = tol_df[tol_df["condition_id"] != "CLEAN"].groupby("model_id")["within_20um_retention_pct"].mean().reindex(model_order)
    axes[1].barh(model_order, ret20, color="#2ca02c")
    axes[1].set_xlabel("Mean Retention (%)")
    axes[1].set_title("+-20 um Tolerance Retention (%)")

    neg_mean = neg_df[neg_df["condition_id"] != "CLEAN"].groupby("model_id")["neg_rate_pct"].mean().reindex(model_order)
    axes[2].barh(model_order, neg_mean, color="#d62728")
    axes[2].set_xlabel("Mean Negative Rate (%)")
    axes[2].set_title("Negative Prediction Rate Under Corruption")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig08_reliability_ccc_tolerance_neg_rate.png")
    plt.close(fig)

    # 9. Subgroup: Zero-width vs Positive-width & Series
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    zw = zero_df[zero_df["condition_id"] != "CLEAN"].groupby("model_id")["zero_raw_mae_um"].mean().reindex(model_order)
    axes[0].barh(model_order, zw, color="#9467bd")
    axes[0].set_xlabel("Mean Corrupted Zero-Width MAE (um)")
    axes[0].set_title("Zero-Width (MANwidth=0, n=770) Corrupted MAE")

    ser_sub = sub_df[(sub_df["subgroup_type"] == "Series") & (sub_df["condition_id"] != "CLEAN") & (sub_df["model_id"].isin(["DL04", "ML05", "ML01", "FM03", "DL05"]))]
    piv_ser = ser_sub.groupby(["subgroup_value", "model_id"])["corrupted_mae_um"].mean().unstack()
    piv_ser.plot(kind="bar", ax=axes[1])
    axes[1].set_ylabel("Mean Corrupted MAE (um)")
    axes[1].set_title("Series-Specific Mean Corrupted MAE")
    axes[1].tick_params(axis="x", rotation=0)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig09_subgroup_zero_width_series_stage.png")
    plt.close(fig)

    # 10. Efficiency vs Mean Corrupted MAE + Matched 4-Condition Comparison
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    eff_sub = eff_df[eff_df["model_id"] != "RF01"]
    axes[0].scatter(eff_sub["elapsed_sec"], eff_sub["mean_corrupted_mae_um"], s=65, color="#ff7f0e")
    for _, r in eff_sub.iterrows():
        axes[0].annotate(r["model_id"], (r["elapsed_sec"] * 1.03, r["mean_corrupted_mae_um"]), fontsize=8)
    axes[0].set_xscale("log")
    axes[0].set_xlabel("Total 16-Condition Inference Wall Time (sec, log)")
    axes[0].set_ylabel("Mean Corrupted MAE (um)")
    axes[0].set_title("Accuracy-Robustness-Efficiency Trade-Off")
    axes[0].grid(alpha=0.25)

    m_ord = matched_df.sort_values("matched_mean_mae_um", ascending=True)
    axes[1].barh(m_ord["model_id"], m_ord["matched_mean_mae_um"], color="#17becf")
    axes[1].set_xlabel("Mean MAE on 4 Targeted Conditions (um)")
    axes[1].set_title("Matched 4-Condition Comparison (FM04 Blocked Parity)")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig10_efficiency_readiness_and_matched_targeted.png")
    plt.close(fig)

    print(json.dumps({"figures_created": len(list(fig_dir.glob("*.png"))), "svg_created": len(list(fig_dir.glob("*.svg")))}, indent=2))


if __name__ == "__main__":
    main()
