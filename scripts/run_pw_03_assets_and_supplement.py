"""PW06 Phase 3 & 5: Publication Figures (SVG/PDF/PNG), Graphical Abstract, Tables & Supplementary."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
PUB_DIR = REPO_ROOT / "manuscript" / "publication_v1.2"
FIG_DIR = PUB_DIR / "figures"
TAB_DIR = PUB_DIR / "tables"
SUPP_DIR = PUB_DIR / "supplementary"

RUN34_DIR = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"
HANDOFF_TAB = REPO_ROOT / "for_review" / "PAPER_WRITING_HANDOFF" / "CANONICAL_RESULT_TABLES"

# Muted, accessible scientific palette
SLATE = "#3B5B7C"
SAGE = "#5B8266"
SAND = "#C9A96E"
VIOLET = "#7A6A8C"
CHARCOAL = "#2D3748"
MUTED_GRAY = "#94A3B8"
BG_LIGHT = "#F8FAFC"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.3,
    "axes.facecolor": "#FFFFFF",
    "figure.facecolor": "#FFFFFF",
    "savefig.dpi": 300,
})


def _save(fig: plt.Figure, name: str, df: pd.DataFrame | None = None) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for ext in ["svg", "pdf", "png"]:
        fig.savefig(FIG_DIR / f"{name}.{ext}", bbox_inches="tight")
    plt.close(fig)
    if df is not None:
        df.to_csv(FIG_DIR / f"{name}_data.csv", index=False)


def readable(pid: str) -> str:
    m = {
        "ML01__RP00__AU00": "E01/B01: Extra Trees Raw",
        "ML02__RP00__AU00": "B02: Random Forest Raw",
        "ML04__RP00__AU00": "B03: XGBoost Raw",
        "ML05__RP00__AU00": "E02/B04: LightGBM Raw",
        "ML06__RP00__AU00": "B05: CatBoost Raw",
        "DL03__RP00__AU00": "B06: RealMLP Raw",
        "DL04__RP00__AU00": "B07: TabR Raw",
        "DL05__RP00__AU00": "B08: TabM Raw",
        "FM03__RP00__AU00": "B09: TabICLv2 Raw",
        "SG04__RP00__AU00": "B10: LITETime Raw",
        "SG06__RP00__AU00": "B11: MultiROCKET-HYDRA Raw",
        "RF01__RP00__AU00": "B12: Dummy Mean",
        "RF02__RP00__AU00": "B13: Linear Regression",
        "ML01__RP05__AU03": "E03: ET Raw+SNV Noise",
        "ML01__RP05__AU01": "E04: ET Raw+SNV Bright",
        "ML01__RP05__AU02": "E05: ET Raw+SNV Contrast",
        "HY03_SINGLE_RAW__RP00__AU04_UM01": "E06: HY03 Single Raw (50ep)",
        "ML01__RP05__AU04": "E07: ET Raw+SNV Mixed",
        "ML05__RP05__AU04": "E08: LGBM Raw+SNV Mixed",
        "DL03__RP05__AU03": "E09: RealMLP Raw+SNV Noise",
        "ML01__RP02__AU04": "E10: ET SNV Mixed",
        "HY03_DUAL_CONCAT__RP05__AU04": "E11: HY03 Dual Gated (100ep)",
    }
    return m.get(pid, pid)


def make_tables() -> None:
    TAB_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HANDOFF_TAB / "T1_dataset_summary.csv", TAB_DIR / "T1_dataset_characteristics.csv")
    shutil.copy2(HANDOFF_TAB / "T2_32model_participation.csv", TAB_DIR / "T2_model_families_and_selected_configs.csv")

    p22 = pd.read_csv(HANDOFF_TAB / "T3_primary_22_pipeline_results.csv")
    p22["readable_name"] = p22["pipeline_id"].map(readable)
    p22.to_csv(TAB_DIR / "T3_clean_and_corrupted_primary_22.csv", index=False)

    # T4: Representative condition sensitivity (P01-P16)
    cond_df = pd.read_csv(HANDOFF_TAB / "M09_FINAL_PRIMARY_CONDITION_METRICS.csv")
    keep_pids = ["ML01__RP00__AU00", "FM03__RP00__AU00", "ML01__RP05__AU02", "HY03_SINGLE_RAW__RP00__AU04_UM01", "ML01__RP02__AU04"]
    sub_c = cond_df[cond_df["pipeline_id"].isin(keep_pids)].copy()
    piv = sub_c.pivot(index="condition_id", columns="pipeline_id", values="raw_mae_um").reset_index()
    piv.to_csv(TAB_DIR / "T4_representative_corruption_sensitivity.csv", index=False)

    # T5: E01 / E05 / E10 profiles
    t5 = p22[p22["pipeline_id"].isin(["ML01__RP00__AU00", "ML01__RP05__AU02", "ML01__RP02__AU04"])][
        ["pipeline_id", "readable_name", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "raw_worst_condition_mae_um", "raw_worst_condition_id", "is_pareto_c_integrated"]
    ].copy()
    t5["profile_role"] = ["Clean accuracy leader", "Average robustness leader", "Worst-condition leader"]
    t5.to_csv(TAB_DIR / "T5_e01_e05_e10_profiles.csv", index=False)

    shutil.copy2(HANDOFF_TAB / "T5_five_fold_and_loso.csv", TAB_DIR / "T6_cross_protocol_sensitivity.csv")
    shutil.copy2(HANDOFF_TAB / "T7_statistical_7endpoints.csv", TAB_DIR / "T7_statistical_endpoints_and_intervals.csv")

    t8 = p22[p22["pipeline_id"].isin(["ML01__RP00__AU00", "ML01__RP05__AU02", "HY03_SINGLE_RAW__RP00__AU04_UM01", "HY03_DUAL_CONCAT__RP05__AU04", "FM03__RP00__AU00", "SG06__RP00__AU00"])][
        ["pipeline_id", "readable_name", "clean_neg_rate", "raw_clean_mae_um", "nonneg_clean_mae_um", "raw_mean_corrupted_mae_um", "nonneg_mean_corrupted_mae_um"]
    ].copy()
    t8.to_csv(TAB_DIR / "T8_raw_vs_nonneg_and_references.csv", index=False)

    t9 = pd.DataFrame([
        ("L1", "Data Scope", "Single public dataset (krkCMd, N=19,098, 4 Series, 36 images); no external dataset validation."),
        ("L2", "Input Modality", "1D spatial brightness profiles (x1-x501, 6,400 dpi); does not validate arbitrary 2D field cameras."),
        ("L3", "Degradation Model", "16 frozen synthetic profile perturbations assuming label preservation, not physical re-imaging."),
        ("L4", "Cross-Validation", "Overlapping CV training folds; dataset-level candidate-selection dependence remains."),
        ("L5", "Partial Coverage", "FM03 5-fold Fold 0 failed G08 (N=15,264 common support); HY03 absent from 5-fold (loader failures)."),
        ("L6", "Uncertainty Scope", "Conditional fixed-prediction bootstrap intervals specified post-descriptively; no formal p-values or equivalence margins."),
        ("L7", "Reference Track", "Stored AEDwidth/DLMwidth only; RF03 V2 reproduction failed; RF05 blocked; no corruption runs."),
    ], columns=["lim_id", "category", "summary"])
    t9.to_csv(TAB_DIR / "T9_limitations_summary.csv", index=False)


def make_figures() -> None:
    raw_df = pd.read_csv(REPO_ROOT / "data" / "raw" / "krkCMd_table.csv")
    x_cols = [f"x{i}" for i in range(1, 502)]
    p22 = pd.read_csv(TAB_DIR / "T3_clean_and_corrupted_primary_22.csv")
    t4 = pd.read_csv(TAB_DIR / "T4_representative_corruption_sensitivity.csv")
    t6_cross = pd.read_csv(REPO_ROOT / "manuscript" / "final" / "tables" / "T6_cross_protocol_effects.csv")
    t7 = pd.read_csv(TAB_DIR / "T7_statistical_endpoints_and_intervals.csv")

    # F1: Measurement robustness (Actual clean profile + mathematical contrast 0.6x / shift illustration)
    pw_row = raw_df[raw_df["MANwidth"] > 220].iloc[0]
    prof = pw_row[x_cols].values.astype(float)
    p10 = np.clip(prof.mean() + 0.6 * (prof - prof.mean()), 0, 255)
    coords = np.arange(1, 502)
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(coords, prof, color=SLATE, lw=1.4, label=f"Original profile (MANwidth = {pw_row['MANwidth']:.1f} um)")
    ax.plot(coords, p10, color=SAND, lw=1.3, ls="--", label="Contrast 0.6x (P10) — compresses crack trough")
    ax.set_xlabel("Spatial coordinate (x1 to x501)")
    ax.set_ylabel("Brightness intensity (0-255)")
    ax.set_title("Spatial Brightness Profile Under Contrast Degradation")
    ax.set_xlim(1, 501)
    ax.set_ylim(0, 260)
    ax.legend(loc="lower right")
    ax.grid(alpha=0.22)
    _save(fig, "F1_measurement_robustness", pd.DataFrame({"coord": coords, "clean": prof, "p10_contrast_06": p10}))

    # F2: Research framework
    fig, ax = plt.subplots(figsize=(6.8, 2.8))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.0)
    f2_boxes = [
        (0.2, 1.3, 1.7, 1.4, "Spatial Profiles\nx1..x501 (0-255)\nN = 19,098\nMANwidth (um)", BG_LIGHT, SLATE),
        (2.3, 1.3, 1.9, 1.4, "5 Model Paradigms\nTrees, Tabular DL,\nTabICLv2, Signal,\nHY03 1D-CNN", BG_LIGHT, SAGE),
        (4.6, 2.2, 2.2, 1.3, "Representation & Aug.\nRP00 / RP02 SNV / RP05\nTraining-only AU01-AU04\n(2x fitting rows)", BG_LIGHT, VIOLET),
        (4.6, 0.4, 2.2, 1.3, "Controlled Degradation\nHeld-out CLEAN +\n16 synthetic P01-P16\n(3-fold, 5-fold, LOSO)", BG_LIGHT, SAND),
        (7.3, 1.3, 2.4, 1.4, "Trade-Off Outcomes\nClean vs Mean Corr.\nvs Worst-Condition MAE\n+ M08C Bootstrap", BG_LIGHT, CHARCOAL),
    ]
    for x, y, w, h, txt, fc, ec in f2_boxes:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07", facecolor=fc, edgecolor=ec, lw=1.3))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.0, color=CHARCOAL)
    for x1, y1, x2, y2 in [(1.9, 2.0, 2.3, 2.0), (4.2, 2.3, 4.6, 2.8), (4.2, 1.7, 4.6, 1.1), (6.8, 2.8, 7.3, 2.2), (6.8, 1.1, 7.3, 1.8)]:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=CHARCOAL, lw=1.1))
    ax.set_title("Multi-Paradigm Research Framework", fontsize=9.5)
    _save(fig, "F2_research_framework")

    # F3: Experimental methodology (clean vs aug vs corruption + grouped CV)
    fig, ax = plt.subplots(figsize=(6.8, 2.8))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.0)
    f3_boxes = [
        (0.2, 1.3, 2.0, 1.4, "Series+Image Splits\n3-Fold (66 slots)\n5-Fold (54 slots)\nLOSO (32 slots)", BG_LIGHT, SLATE),
        (2.7, 2.2, 2.2, 1.3, "Training Folds Only\nOriginal + 1x AU01-04\n(PCG64 deterministic;\nno blur, target fixed)", BG_LIGHT, SAGE),
        (2.7, 0.4, 2.2, 1.3, "Held-Out Test Folds\nNo augmentation;\nCLEAN + P01..P16\n(17 eval conditions)", BG_LIGHT, SAND),
        (5.4, 1.3, 2.0, 1.4, "Raw vs Clipping\nPrimary: raw predictions\nSeparate: max(0, y_raw)\n(ZW/PW & tolerance)", BG_LIGHT, VIOLET),
        (7.8, 1.3, 2.0, 1.4, "Inference & Audit\n2D Pareto Frontier\nM08C 10k-draw CI\nReference Track Audit", BG_LIGHT, CHARCOAL),
    ]
    for x, y, w, h, txt, fc, ec in f3_boxes:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07", facecolor=fc, edgecolor=ec, lw=1.3))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.0, color=CHARCOAL)
    for x1, y1, x2, y2 in [(2.2, 2.3, 2.7, 2.8), (2.2, 1.7, 2.7, 1.1), (4.9, 2.8, 5.4, 2.2), (4.9, 1.1, 5.4, 1.8), (7.4, 2.0, 7.8, 2.0)]:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=CHARCOAL, lw=1.1))
    ax.set_title("Grouped Training-Only Augmentation and Evaluation Pipeline", fontsize=9.5)
    _save(fig, "F3_experimental_methodology")

    # F4: Model performance (20 non-dummy/linear pipelines)
    sub = p22[~p22["pipeline_id"].isin(["RF01__RP00__AU00", "RF02__RP00__AU00"])].sort_values("raw_mean_corrupted_mae_um")
    fig, ax = plt.subplots(figsize=(6.8, 5.0))
    y = np.arange(len(sub))
    ax.barh(y - 0.18, sub["raw_clean_mae_um"], height=0.35, color=SLATE, label="Clean MAE (um)")
    ax.barh(y + 0.18, sub["raw_mean_corrupted_mae_um"], height=0.35, color=SAND, label="Mean Corrupted MAE (um)")
    ax.set_yticks(y)
    ax.set_yticklabels(sub["readable_name"], fontsize=7.0)
    ax.set_xlabel("MAE (um) — Protocol B 3-Fold (N = 19,098)")
    ax.set_title("Primary Clean and Mean Corrupted Performance")
    ax.legend(loc="lower right")
    ax.grid(axis="x", alpha=0.22)
    _save(fig, "F4_model_performance", sub[["pipeline_id", "readable_name", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]])

    # F5: Corruption sensitivity across P01-P16
    t4_plot = t4.set_index("condition_id")
    order = ["CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12", "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40", "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20", "P14_impulse_002", "P15_downsample_4", "P16_combined"]
    t4_plot = t4_plot.loc[[c for c in order if c in t4_plot.index]]
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    x = np.arange(len(t4_plot))
    styles = [
        ("ML01__RP00__AU00", "E01: ET Raw", SLATE, "-"),
        ("FM03__RP00__AU00", "B09: TabICLv2 Raw", MUTED_GRAY, "--"),
        ("ML01__RP05__AU02", "E05: ET Raw+SNV Contrast", SAGE, "-"),
        ("HY03_SINGLE_RAW__RP00__AU04_UM01", "E06: HY03 Single Raw", VIOLET, "-."),
        ("ML01__RP02__AU04", "E10: ET SNV Mixed", SAND, ":"),
    ]
    for col_id, lbl, c, ls in styles:
        if col_id in t4_plot.columns:
            ax.plot(x, t4_plot[col_id], color=c, ls=ls, lw=1.6, marker="o", ms=3, label=lbl)
    ax.set_xticks(x)
    ax.set_xticklabels([c.split("_")[0] for c in t4_plot.index], rotation=45, ha="right", fontsize=7.0)
    ax.set_ylabel("Raw MAE (um)")
    ax.set_title("Condition-Wise Sensitivity Across Clean and 16 Perturbations")
    ax.legend(loc="upper left", ncol=2)
    ax.grid(alpha=0.22)
    _save(fig, "F5_corruption_sensitivity", t4_plot.reset_index())

    # F6: 2D Pareto frontier
    sub_z = p22[~p22["pipeline_id"].isin(["RF01__RP00__AU00", "RF02__RP00__AU00"])].copy()
    par = sub_z[sub_z["is_pareto_c_integrated"] == True].sort_values("raw_clean_mae_um")
    nonpar = sub_z[sub_z["is_pareto_c_integrated"] == False]
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.scatter(nonpar["raw_clean_mae_um"], nonpar["raw_mean_corrupted_mae_um"], color=MUTED_GRAY, s=42, label="Dominated pipelines")
    ax.plot(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color=SLATE, ls="--", lw=1.3)
    ax.scatter(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color=SLATE, s=68, zorder=5, label="2D Pareto frontier (6 members)")
    e10 = sub_z[sub_z["pipeline_id"] == "ML01__RP02__AU04"].iloc[0]
    ax.scatter([e10["raw_clean_mae_um"]], [e10["raw_mean_corrupted_mae_um"]], color=SAND, s=70, marker="s", zorder=6, label="E10 (lowest worst-cond: 29.77 um)")
    for _, r in par.iterrows():
        lbl = str(r["approved_role"]).split("/")[0].strip()
        ax.annotate(lbl, (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=7.3, fontweight="bold", color=CHARCOAL)
    ax.annotate("E10", (e10["raw_clean_mae_um"], e10["raw_mean_corrupted_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=7.3, fontweight="bold", color=CHARCOAL)
    ax.set_xlabel("Raw Clean MAE (um)")
    ax.set_ylabel("Raw Mean Corrupted MAE (um)")
    ax.set_title("Two-Dimensional Accuracy-Robustness Pareto Frontier")
    ax.legend(loc="upper right")
    ax.grid(alpha=0.22)
    _save(fig, "F6_accuracy_robustness_tradeoffs", sub_z[["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "raw_worst_condition_mae_um", "is_pareto_c_integrated"]])

    # F7: Cross-protocol consistency for E05 - E01 (C3)
    c3_row = t6_cross[t6_cross["endpoint_id"] == "C3"].iloc[0]
    labels = ["Primary 3-Fold\n(Obs-pooled)", "5-Fold\n(Obs-pooled)", "LOSO\n(Obs-pooled)", "LOSO\n(Series-balanced)"]
    vals = [c3_row["three_fold_obs_um"], c3_row["five_fold_obs_um"], c3_row["loso_obs_um"], c3_row["loso_sb_um"]]
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    ax.bar(labels, vals, color=[SLATE, SAGE, SAND, VIOLET], width=0.52)
    ax.axhline(0, color=CHARCOAL, lw=0.9)
    for i, v in enumerate(vals):
        ax.text(i, v - 1.1, f"{v:.2f} um", ha="center", va="top", fontsize=7.5, color="#FFFFFF", fontweight="bold")
    ax.set_ylabel("E05 minus E01 Mean Corrupted MAE (um)")
    ax.set_title("Cross-Protocol Consistency of E05 vs E01 Robustness Gain")
    ax.set_ylim(-20, 1)
    ax.grid(axis="y", alpha=0.22)
    _save(fig, "F7_cross_protocol_consistency", pd.DataFrame({"protocol": labels, "delta_um": vals}))

    # F8: Conditional uncertainty forest plot
    pri = t7[(t7["scheme"] == "STRATIFIED_SERIES_IMAGE_CLUSTER") & (t7["estimand"] == "OBSERVATION_POOLED")].copy()
    ep_lbls = {
        "C1a": "C1a: E06 - E01 (Clean)",
        "C1b": "C1b: E06 - E01 (MeanCorr)",
        "C2": "C2: E06 - E07 (MeanCorr)",
        "C3": "C3: E05 - E01 (MeanCorr)",
        "C4": "C4: E10 - E07 (WorstCond)",
        "C5": "C5: E09 - E01 (MeanCorr ZW)",
        "C6": "C6: B09 - E01 (Clean)",
    }
    pri["label"] = pri["endpoint_id"].map(ep_lbls)
    pri = pri.iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.axvline(0, color=CHARCOAL, ls="--", lw=1.0)
    for i, r in pri.iterrows():
        col = SLATE if r["bonf_dir"] != "INCLUDES_ZERO" else MUTED_GRAY
        ax.plot([r["bonf_lo"], r["bonf_hi"]], [i, i], color=col, lw=2.0, alpha=0.65, label="99.29% Bonferroni CI" if i == 0 else "")
        ax.plot([r["marg_lo"], r["marg_hi"]], [i, i], color=col, lw=4.2, alpha=0.95, label="95% Marginal CI" if i == 0 else "")
        ax.scatter([r["observed_delta_um"]], [i], color=CHARCOAL, s=36, zorder=5)
    ax.set_yticks(np.arange(len(pri)))
    ax.set_yticklabels(pri["label"], fontsize=7.5)
    ax.set_xlabel("Conditional Signed Difference A - B (um)")
    ax.set_title("Conditional Image-Cluster Bootstrap Uncertainty (10,000 Stratified Draws)")
    ax.legend(loc="lower left")
    ax.grid(axis="x", alpha=0.22)
    _save(fig, "F8_conditional_uncertainty", pri)

    # Graphical Abstract
    fig, ax = plt.subplots(figsize=(7.2, 2.4))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.2)
    ga_boxes = [
        (0.2, 0.6, 2.1, 2.0, "1. Clean Accuracy\nE01 Extra Trees: 14.80 um\nB09 TabICLv2: 14.96 um\n(N = 19,098 profiles)", BG_LIGHT, SLATE),
        (2.7, 0.6, 2.1, 2.0, "2. Input Degradation\n16 synthetic perturbations\nE01 collapses to 39.05 um\n(132.78 um under P10)", BG_LIGHT, SAND),
        (5.2, 0.6, 2.2, 2.0, "3. Enhancement\nE05 (Raw+SNV + AU02):\n24.08 um (-38.3%)\nE06 (HY03): 24.45 um", BG_LIGHT, SAGE),
        (7.8, 0.6, 2.0, 2.0, "4. Objective Trade-Off\nClean: E01 (14.80 um)\nMean Corr: E05 (24.08 um)\nWorst: E10 (29.77 um)", BG_LIGHT, VIOLET),
    ]
    for x, y, w, h, txt, fc, ec in ga_boxes:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", facecolor=fc, edgecolor=ec, lw=1.4))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.1, color=CHARCOAL)
    for x1, x2 in [(2.3, 2.7), (4.8, 5.2), (7.4, 7.8)]:
        ax.annotate("", xy=(x2, 1.6), xytext=(x1, 1.6), arrowprops=dict(arrowstyle="->", color=CHARCOAL, lw=1.4))
    ax.set_title("Graphical Abstract: Beyond Clean Accuracy in Profile-Based Concrete Crack-Width Estimation", fontsize=9.0)
    _save(fig, "Graphical_Abstract")


def write_supplementary() -> None:
    SUPP_DIR.mkdir(parents=True, exist_ok=True)
    # Copy key supplementary tables
    for fn in ["M09_FINAL_PRIMARY_CONDITION_METRICS.csv", "M09_FINAL_SUBGROUP_RESULTS.csv", "M09_FINAL_ZERO_POSITIVE_WIDTH_RESULTS.csv", "M09_FINAL_ANALYTICAL_TOLERANCE_RESULTS.csv", "M09_FINAL_PARETO_REGISTER.csv", "M09_FINAL_RESOURCE_EVIDENCE_REGISTER.csv"]:
        shutil.copy2(HANDOFF_TAB / fn, SUPP_DIR / fn)

    (SUPP_DIR / "README_SUPPLEMENTARY_INDEX.md").write_text(
        "# Supplementary Materials Index (krkCMd v1.2)\n\n"
        "1. Complete 32-Model Registry (`configs/model_registry.yaml` & `PW05_CANONICAL_SCIENTIFIC_FACT_REGISTER.csv`)\n"
        "2. Full Representation, Augmentation & Corruption Registries (`CANONICAL_REPRESENTATION_AUGMENTATION_CORRUPTION_REGISTER.csv`)\n"
        "3. Full Per-Condition Robustness Metrics (`M09_FINAL_PRIMARY_CONDITION_METRICS.csv`)\n"
        "4. Subgroup (Series/Stage/Image), Zero-Width/Positive-Width & Analytical Tolerance Tables\n"
        "5. Three-Fold, Five-Fold & LOSO Sensitivity Tables (including Series-balanced LOSO)\n"
        "6. Seven Statistical Endpoints & 20,000-Draw Conditional Bootstrap Intervals\n"
        "7. Reproducibility Guide, Limitations Register & Claim-to-Evidence Matrix\n",
        encoding="utf-8",
    )


def main() -> None:
    make_tables()
    make_figures()
    write_supplementary()
    print(json.dumps({
        "tables": len(list(TAB_DIR.glob("*.csv"))),
        "svg_figures": len(list(FIG_DIR.glob("*.svg"))),
        "pdf_figures": len(list(FIG_DIR.glob("*.pdf"))),
        "png_figures": len(list(FIG_DIR.glob("*.png"))),
    }, indent=2))


if __name__ == "__main__":
    main()
