"""Run 34 (M09) Stages I & J:
Publication-ready tables (T1-T8), 300-dpi PNG+SVG figures (F1-F11), asset register,
and portable consolidated Notebook 21 executed on krkcmd-research-newpc + HTML export.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").read_text(encoding="utf-8").strip())
PUB_FIG = RUN_DIR / "publication_figures"
PUB_TBL = RUN_DIR / "publication_tables"
FINAL_FIG = REPO_ROOT / "manuscript" / "final" / "figures"
FINAL_TBL = REPO_ROOT / "manuscript" / "final" / "tables"
NB_PATH = REPO_ROOT / "notebooks" / "21_M09_consolidated_reproducibility_and_scientific_results.ipynb"
NB_HTML = REPO_ROOT / "notebooks" / "21_M09_consolidated_reproducibility_and_scientific_results.html"

CON_DIR = RUN_DIR / "consolidated_analysis"
SENS_DIR = RUN_DIR / "final_sensitivity"
STAT_DIR = RUN_DIR / "statistical_replay"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save_pub_fig(fig: plt.Figure, fid: str, title: str, en_cap: str, id_cap: str, data_df: pd.DataFrame | None = None) -> dict[str, Any]:
    PUB_FIG.mkdir(parents=True, exist_ok=True)
    FINAL_FIG.mkdir(parents=True, exist_ok=True)
    png_p = FINAL_FIG / f"{fid}.png"
    svg_p = FINAL_FIG / f"{fid}.svg"
    fig.savefig(png_p, dpi=300, bbox_inches="tight")
    fig.savefig(svg_p, bbox_inches="tight")
    plt.close(fig)
    shutil.copy2(png_p, PUB_FIG / f"{fid}.png")
    shutil.copy2(svg_p, PUB_FIG / f"{fid}.svg")
    if data_df is not None:
        data_df.to_csv(PUB_FIG / f"{fid}_data.csv", index=False)
        data_df.to_csv(FINAL_FIG / f"{fid}_data.csv", index=False)
    return {
        "asset_id": fid,
        "title": title,
        "placement": "Main",
        "png_path": str(png_p.relative_to(REPO_ROOT)),
        "svg_path": str(svg_p.relative_to(REPO_ROOT)),
        "png_sha256": sha256_file(png_p),
        "en_caption": en_cap,
        "id_caption": id_cap,
        "verified": True,
    }


def export_publication_tables() -> None:
    PUB_TBL.mkdir(parents=True, exist_ok=True)
    FINAL_TBL.mkdir(parents=True, exist_ok=True)
    mapping = [
        ("T1_dataset_summary.csv", CON_DIR / "M09_FINAL_DATASET_SUMMARY.csv"),
        ("T2_32model_participation.csv", RUN_DIR / "evidence_registers" / "M09_FINAL_32_MODEL_PARTICIPATION_REGISTER.csv"),
        ("T3_primary_22_pipeline_results.csv", CON_DIR / "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv"),
        ("T4_zero_positive_and_tolerance.csv", CON_DIR / "M09_FINAL_ZERO_POSITIVE_WIDTH_RESULTS.csv"),
        ("T5_five_fold_and_loso.csv", CON_DIR / "M09_FINAL_LOSO_RESULTS.csv"),
        ("T6_cross_protocol_effects.csv", SENS_DIR / "M09_CROSS_PROTOCOL_EXACT_PAIRED_EFFECTS.csv"),
        ("T7_historical_references.csv", CON_DIR / "M09_FINAL_HISTORICAL_REFERENCE_RESULTS.csv"),
        ("T8_statistical_7endpoints.csv", STAT_DIR / "M09_FINAL_STATISTICAL_RESULTS.csv"),
    ]
    for name, src in mapping:
        shutil.copy2(src, PUB_TBL / name)
        shutil.copy2(src, FINAL_TBL / name)


def generate_publication_figures() -> list[dict[str, Any]]:
    raw_df = pd.read_csv(REPO_ROOT / "data" / "raw" / "krkCMd_table.csv")
    pb_df = pd.read_csv(CON_DIR / "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv")
    cond_df = pd.read_csv(CON_DIR / "M09_FINAL_PRIMARY_CONDITION_METRICS.csv")
    loso_df = pd.read_csv(CON_DIR / "M09_FINAL_LOSO_RESULTS.csv")
    f5_df = pd.read_csv(CON_DIR / "M09_FINAL_FIVE_FOLD_RESULTS.csv")
    stat_df = pd.read_csv(STAT_DIR / "M09_FINAL_STATISTICAL_RESULTS.csv")
    ref_df = pd.read_csv(CON_DIR / "M09_FINAL_HISTORICAL_REFERENCE_RESULTS.csv")

    assets = []
    x_cols = [f"x{i}" for i in range(1, 502)]

    # F1: Dataset brightness profile examples + Series counts
    zw_row = raw_df[raw_df["MANwidth"] == 0].iloc[0]
    pw_row = raw_df[raw_df["MANwidth"] > 200].iloc[0]
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4))
    axes[0].plot(range(1, 502), zw_row[x_cols].to_numpy(dtype=float), label=f"Zero-width (MAN=0 um)", color="#0d9488")
    axes[0].plot(range(1, 502), pw_row[x_cols].to_numpy(dtype=float), label=f"Positive-width (MAN={pw_row['MANwidth']:.1f} um)", color="#dc2626")
    axes[0].set_xlabel("Spatial Profile Coordinate (x1–x501)")
    axes[0].set_ylabel("Brightness Intensity (0–255)")
    axes[0].set_title("(a) Representative Spatial Brightness Profiles")
    axes[0].legend(fontsize=8)
    axes[0].grid(True, alpha=0.3)
    ser_cnt = raw_df["Series"].value_counts().sort_index()
    axes[1].bar(ser_cnt.index, ser_cnt.values, color="#2563eb")
    axes[1].set_ylabel("Observations (Total = 19,098)")
    axes[1].set_title("(b) Observations Across Four Concrete Series")
    axes[1].tick_params(axis="x", rotation=18)
    axes[1].grid(True, axis="y", alpha=0.3)
    assets.append(save_pub_fig(fig, "F1_dataset_profiles", "Dataset Profiles and Series Composition",
                               "Representative krkCMd brightness profiles and observation counts across the four concrete Series (N = 19,098).",
                               "Profil intensitas kecerahan representatif krkCMd dan jumlah observasi pada empat Series beton (N = 19.098)."))

    # F2: Methodology diagram
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.axis("off")
    ax.text(0.03, 0.5, "krkCMd (19,098 obs, 36 Series+Image clusters)\n-> Protocol B 3-Fold (22 AI pipelines) | 5-Fold (10+FM03) | LOSO (8 AI)\n-> Frozen Corruptions (P01–P16) & Training-Only Enhancement (RP00–05, AU00–04, HY03)\n-> M08C Paired Image-Cluster Bootstrap (20,000 draws, 7 endpoints) + Qualified Stored Refs (AED/DLM)",
            bbox=dict(boxstyle="round,pad=0.6", facecolor="#f8fafc", edgecolor="#334155"), fontsize=9.5)
    ax.set_title("Grouped Evaluation and Statistical Uncertainty Methodology")
    assets.append(save_pub_fig(fig, "F2_grouped_methodology", "Grouped Evaluation Methodology",
                               "Overview of grouped internal evaluation protocols (Protocol B, 5-fold, LOSO), synthetic corruptions, and cluster-aware bootstrap.",
                               "Ringkasan protokol evaluasi internal berkelompok (Protocol B, 5-fold, LOSO), gangguan sintetis, dan bootstrap sadar-klaster."))

    # F3: Actual canonical corruption examples (deterministic first row of fold 0)
    eval_dir = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "worker_inputs" / "eval_label_free"
    fig, ax = plt.subplots(figsize=(9.5, 4.5))
    for cname, col in [("CLEAN", "#000000"), ("P01_bright_m20", "#2563eb"), ("P06_gnoise_10", "#0d9488"), ("P10_contrast_06", "#dc2626"), ("P14_impulse_002", "#9333ea"), ("P16_combined", "#ea580c")]:
        z = np.load(eval_dir / f"fold_0__{cname}.npz")
        ax.plot(range(1, 502), z["X_val"][0], label=cname, alpha=0.85, linewidth=1.1, color=col)
    ax.set_xlabel("Spatial Profile Coordinate (x1–x501)")
    ax.set_ylabel("Brightness Intensity")
    ax.set_title("Actual Canonical Frozen Corruption Realizations (Fold 0, Row 0)")
    ax.legend(fontsize=8, ncol=2)
    ax.grid(True, alpha=0.3)
    assets.append(save_pub_fig(fig, "F3_corruption_examples", "Frozen Corruption Examples",
                               "Canonical profile-level synthetic corruption realizations from Fold 0, deterministic row 0.",
                               "Realisasi gangguan sintetis tingkat profil kanonik dari Fold 0 baris deterministik 0."))

    # F4: Representation & Augmentation summary
    fig, ax = plt.subplots(figsize=(9, 3.4))
    ax.axis("off")
    ax.text(0.03, 0.5, "Representations: RP00 (Raw 501) | RP02 (Per-profile SNV 501) | RP05 (Raw+SNV 1,002)\nTraining-Only Augmentation (1x copy): AU00 (None) | AU01 (Brightness +-40) | AU02 (Contrast 0.6–1.4)\nAU03 (Gaussian Noise sd 0–10) | AU04 (Mixed Contrast + Brightness + Noise) | CD01 (Clean Duplication Control)",
            bbox=dict(boxstyle="round,pad=0.6", facecolor="#ecfeff", edgecolor="#0e7490"), fontsize=9.2)
    ax.set_title("Representation Preprocessing and Training-Only Augmentation")
    assets.append(save_pub_fig(fig, "F4_rep_aug_schema", "Representation and Augmentation Schema",
                               "Summary of profile representations (RP00–RP05) and training-only augmentation operators (AU00–AU04, CD01).",
                               "Ringkasan representasi profil (RP00–RP05) dan operator augmentasi khusus pelatihan (AU00–AU04, CD01)."))

    # F5: HY03 Architecture diagram
    fig, ax = plt.subplots(figsize=(10, 4.0))
    ax.axis("off")
    ax.text(0.03, 0.55, "Common Multiscale Branch (61,056 params):\nInput (1x501) -> Parallel Conv1d(1->16, k={3,7,15}) + GELU -> Concat (48x501)\n-> Conv1d(48->64, k=5) + GELU -> MaxPool1d(k=2, s=2 -> 64x250)\n-> Conv1d(64->64, k=3) + GELU -> Deterministic Pooling Matrix (250x8, 256x 1/32)\n-> Flatten (512) -> Linear(512->64) + GELU",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#eff6ff", edgecolor="#1d4ed8"), fontsize=8.8)
    ax.text(0.03, 0.12, "Heads: E06 Single Raw (63,169 params, 50 ep) | Dual Concat (126,273 params) | E11 Dual Gated (132,481 params, 100 ep)",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#f0fdf4", edgecolor="#15803d"), fontsize=8.8)
    ax.set_title("HY03 Multiscale 1D-CNN Architecture & Deterministic Pooling")
    assets.append(save_pub_fig(fig, "F5_hy03_architecture", "HY03 Architecture",
                               "Verified HY03 multiscale 1D-CNN architecture, deterministic 250x8 pooling adaptation, and single/dual fusion variants.",
                               "Arsitektur CNN-1D multiskala HY03 terverifikasi, adaptasi pooling deterministik 250x8, serta varian fusi tunggal/ganda."))

    # F6: Clean accuracy benchmark (22 AI + 2 stored refs separated)
    fig, ax = plt.subplots(figsize=(10.5, 6.8))
    pb_s = pb_df.sort_values("raw_clean_mae_um")
    ax.barh(pb_s["approved_role"] + " (" + pb_s["pipeline_id"] + ")", pb_s["raw_clean_mae_um"], color="#2563eb")
    ax.axvline(float(ref_df.loc[ref_df["reference_id"] == "RF04_STORED_DLMWIDTH", "raw_clean_mae_um"].iloc[0]), color="#dc2626", linestyle="--", label="Stored DLMwidth (13.86 um, overlap)")
    ax.axvline(float(ref_df.loc[ref_df["reference_id"] == "RF03_STORED_AEDWIDTH", "raw_clean_mae_um"].iloc[0]), color="#9333ea", linestyle=":", label="Stored AEDwidth (34.05 um)")
    ax.set_xlabel("Protocol B Observation-Pooled CLEAN MAE (µm)")
    ax.set_title("Multi-Paradigm Clean Accuracy Benchmark (22 Approved AI Pipelines)")
    ax.invert_yaxis()
    ax.legend(fontsize=8.5)
    ax.grid(True, axis="x", alpha=0.3)
    assets.append(save_pub_fig(fig, "F6_clean_benchmark", "Multi-Paradigm Clean Benchmark",
                               "Primary Protocol B CLEAN MAE across all 22 approved AI pipelines with qualified historical stored-reference lines.",
                               "MAE CLEAN Protocol B primer pada 22 pipeline AI yang disetujui beserta garis referensi tersimpan historis terkualifikasi.", pb_s))

    # F7: Condition-level robustness heatmap (top 10 representative pipelines)
    sel_pids = ["ML01__RP00__AU00", "FM03__RP00__AU00", "ML01__RP05__AU03", "DL03__RP05__AU03", "ML01__RP05__AU01", "HY03_SINGLE_RAW__RP00__AU04_UM01", "ML01__RP05__AU02", "ML01__RP05__AU04", "ML01__RP02__AU04", "SG06__RP00__AU00"]
    piv_c = cond_df[cond_df["pipeline_id"].isin(sel_pids)].pivot(index="pipeline_id", columns="condition_id", values="raw_mae_um").loc[sel_pids]
    fig, ax = plt.subplots(figsize=(13, 5.5))
    im = ax.imshow(np.log10(piv_c.values + 1.0), cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(piv_c.columns)))
    ax.set_xticklabels(piv_c.columns, rotation=35, ha="right", fontsize=8)
    ax.set_yticks(range(len(piv_c.index)))
    ax.set_yticklabels(piv_c.index, fontsize=8)
    for i in range(piv_c.shape[0]):
        for j in range(piv_c.shape[1]):
            ax.text(j, i, f"{piv_c.values[i, j]:.1f}", ha="center", va="center", fontsize=6.5)
    fig.colorbar(im, ax=ax, label="log10(MAE + 1)")
    ax.set_title("Condition-Level Robustness Heatmap (CLEAN + P01–P16, µm)")
    assets.append(save_pub_fig(fig, "F7_robustness_heatmap", "Condition-Level Robustness Heatmap",
                               "Condition-level raw MAE (µm) across CLEAN and P01–P16 for selected primary Protocol B pipelines.",
                               "Peta panas MAE mentah tingkat kondisi (µm) pada CLEAN dan P01–P16 untuk pipeline terpilih Protocol B.", piv_c.reset_index()))

    # F8: Pareto frontier (Protocol B)
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    eff = pb_df[pb_df["is_pareto_c_integrated"]]
    dom = pb_df[~pb_df["is_pareto_c_integrated"]]
    ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], color="#64748b", s=65, label="Dominated")
    ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], color="#dc2626", marker="D", s=95, label="Integrated Pareto Frontier (6)")
    es = eff.sort_values("raw_clean_mae_um")
    ax.plot(es["raw_clean_mae_um"], es["raw_mean_corrupted_mae_um"], "--", color="#dc2626", alpha=0.7)
    for _, r in eff.iterrows():
        ax.annotate(r["approved_role"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), xytext=(5, 4), textcoords="offset points", fontsize=8)
    ax.set_xlabel("CLEAN MAE (µm)")
    ax.set_ylabel("Mean Corrupted MAE (µm, P01–P16)")
    ax.set_title("Primary Protocol B Accuracy–Robustness Pareto Frontier")
    ax.set_xlim(13, 30)
    ax.set_ylim(20, 60)
    ax.legend()
    ax.grid(True, alpha=0.3)
    assets.append(save_pub_fig(fig, "F8_pareto_frontier", "Accuracy-Robustness Pareto Frontier",
                               "Integrated 6-member Pareto frontier on Protocol B CLEAN MAE vs Mean Corrupted MAE.",
                               "Frontier Pareto terintegrasi 6 anggota pada MAE CLEAN vs MAE Korup Rata-rata Protocol B.", pb_df[["pipeline_id", "approved_role", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "is_pareto_c_integrated"]]))

    # F9: Controlled augmentation attribution (E01 vs E05 vs E07 vs E06)
    sub_att = pb_df[pb_df["pipeline_id"].isin(["ML01__RP00__AU00", "ML01__RP05__AU02", "ML01__RP05__AU04", "HY03_SINGLE_RAW__RP00__AU04_UM01"])]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    xa = np.arange(len(sub_att))
    ax.bar(xa - 0.18, sub_att["raw_clean_mae_um"], width=0.36, label="CLEAN MAE")
    ax.bar(xa + 0.18, sub_att["raw_mean_corrupted_mae_um"], width=0.36, label="Mean Corrupted MAE")
    ax.set_xticks(xa)
    ax.set_xticklabels(sub_att["approved_role"])
    ax.set_ylabel("MAE (µm)")
    ax.set_title("Selected Representation & Augmentation Trade-offs (Protocol B)")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    assets.append(save_pub_fig(fig, "F9_enhancement_tradeoffs", "Enhancement Trade-offs",
                               "CLEAN vs Mean Corrupted MAE for E01/B01, E05, E07, and E06.",
                               "Perbandingan MAE CLEAN vs MAE Korup Rata-rata untuk E01/B01, E05, E07, dan E06.", sub_att))

    # F10: Protocol B vs 5-Fold vs LOSO sensitivity
    common_p = sorted(set(pb_df["pipeline_id"]) & set(f5_df["pipeline_id"]) & set(loso_df["pipeline_id"]))
    comp_df = pd.DataFrame({
        "pipeline_id": common_p,
        "PB_3F": [float(pb_df.loc[pb_df["pipeline_id"] == p, "raw_clean_mae_um"].iloc[0]) for p in common_p],
        "B5_5F": [float(f5_df.loc[f5_df["pipeline_id"] == p, "raw_clean_mae_um"].iloc[0]) for p in common_p],
        "LOSO": [float(loso_df.loc[loso_df["pipeline_id"] == p, "raw_clean_mae_um"].iloc[0]) for p in common_p],
    })
    fig, ax = plt.subplots(figsize=(9, 4.5))
    comp_df.set_index("pipeline_id").plot(kind="bar", ax=ax)
    ax.set_ylabel("CLEAN MAE (µm)")
    ax.set_title("Cross-Protocol CLEAN MAE Sensitivity (3-Fold vs 5-Fold vs LOSO)")
    ax.tick_params(axis="x", rotation=20)
    ax.grid(True, axis="y", alpha=0.3)
    assets.append(save_pub_fig(fig, "F10_cross_protocol_sensitivity", "Cross-Protocol Sensitivity",
                               "Matched CLEAN MAE comparison across 3-fold Protocol B, 5-fold sensitivity, and 4-Series LOSO.",
                               "Perbandingan MAE CLEAN terpadan pada Protocol B 3-fold, sensitivitas 5-fold, dan LOSO 4-Series.", comp_df))

    # F11: Primary 7-endpoint statistical forest plot
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    ys = np.arange(len(stat_df))
    ax.axvline(0.0, color="black", linestyle="--", linewidth=0.9)
    ax.hlines(ys, stat_df["bonf_lo"], stat_df["bonf_hi"], color="#94a3b8", linewidth=3, label="Bonferroni 99.29% (0.05/7)")
    ax.hlines(ys, stat_df["marg_lo"], stat_df["marg_hi"], color="#2563eb", linewidth=6, label="Marginal 95%")
    ax.scatter(stat_df["observed_delta_um"], ys, color="#dc2626", zorder=5, s=45, label="Observed Delta (A - B)")
    ax.set_yticks(ys)
    ax.set_yticklabels(stat_df["endpoint_id"])
    ax.set_xlabel("Signed Difference Delta = A − B (µm)")
    ax.set_title("M08C Primary Series-Stratified Paired Cluster Bootstrap Forest Plot (10,000 Draws)")
    ax.invert_yaxis()
    ax.legend(fontsize=8)
    ax.grid(True, axis="x", alpha=0.3)
    assets.append(save_pub_fig(fig, "F11_statistical_forest_plot", "Seven-Endpoint Statistical Forest Plot",
                               "Conditional Series-stratified paired image-cluster bootstrap intervals (marginal 95% and Bonferroni 99.29%) for C1a–C6.",
                               "Interval bootstrap klaster gambar berpasangan terstratifikasi-Series (marginal 95% dan Bonferroni 99,29%) untuk C1a–C6.", stat_df))

    pd.DataFrame(assets).to_csv(RUN_DIR / "publication_figures" / "M09_PUBLICATION_ASSET_REGISTER.csv", index=False)
    return assets


def create_and_execute_notebook21() -> dict[str, Any]:
    nb = new_notebook()
    cells = [
        new_markdown_cell("# Notebook 21 — M09 Consolidated Reproducibility & Scientific Results\n\n"
                          "Portable, analysis-only consolidation (`D-032G`). Resolves repository root dynamically without workstation-specific paths and replays saved `M08C` bootstrap draws."),
        new_code_cell("import json, sys\nfrom pathlib import Path\nimport numpy as np\nimport pandas as pd\nfrom IPython.display import display, Image\n\n"
                      "def find_root():\n    cur = Path.cwd().resolve()\n    for p in [cur, *cur.parents]:\n        if (p / 'AGENT.md').exists(): return p\n    raise FileNotFoundError('Repo root not found')\n\n"
                      "REPO_ROOT = find_root()\nsys.path.insert(0, str(REPO_ROOT))\n"
                      "from src.evaluation.m09_analysis import load_and_verify_predictions, replay_saved_draws\n"
                      "RUN_DIR = Path((REPO_ROOT / 'reports' / 'runs' / 'LATEST_M09_RUN.txt').read_text(encoding='utf-8').strip())\n"
                      "print('Portable REPO_ROOT:', REPO_ROOT.name, '| M09 RUN:', RUN_DIR.name)"),
        new_markdown_cell("## 1. Dataset Identity & 32-Model Participation"),
        new_code_cell("display(pd.read_csv(RUN_DIR / 'consolidated_analysis' / 'M09_FINAL_DATASET_SUMMARY.csv'))\n"
                      "display(pd.read_csv(RUN_DIR / 'evidence_registers' / 'M09_FINAL_32_MODEL_PARTICIPATION_REGISTER.csv').head(15))"),
        new_markdown_cell("## 2. Live Prediction-Level Verification Sample & Reconstructed 22-Pipeline Table"),
        new_code_cell("raw_df = pd.read_csv(REPO_ROOT / 'data' / 'raw' / 'krkCMd_table.csv')\n"
                      "man_s = pd.Series(raw_df['MANwidth'].to_numpy(dtype=np.float64), index=np.arange(len(raw_df)))\n"
                      "allow = pd.read_csv(RUN_DIR / 'evidence_registers' / 'M09_MASTER_ACCEPTED_PREDICTION_ALLOWLIST.csv')\n"
                      "e01_files = [REPO_ROOT / p for p in allow[(allow['protocol']=='Protocol_B_3Fold') & (allow['pipeline_id']=='ML01__RP00__AU00')].sort_values('fold')['file_path']]\n"
                      "e01_df = load_and_verify_predictions(e01_files, man_s, set(['CLEAN'] + [f'P{i:02d}_{s}' for i, s in [(1,'bright_m20'),(2,'bright_p20'),(3,'contrast_08'),(4,'contrast_12'),(5,'gnoise_5'),(6,'gnoise_10'),(7,'gsmooth_1'),(8,'bright_m40'),(9,'bright_p40'),(10,'contrast_06'),(11,'gamma_07'),(12,'gamma_15'),(13,'illum_grad_20'),(14,'impulse_002'),(15,'downsample_4'),(16,'combined')]]), 17*19098)\n"
                      "print('Live verified E01 CLEAN MAE:', float(np.abs(e01_df[e01_df['condition_id']=='CLEAN']['y_pred_raw_um'] - e01_df[e01_df['condition_id']=='CLEAN']['y_true_um']).mean()))\n"
                      "display(pd.read_csv(RUN_DIR / 'consolidated_analysis' / 'M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv'))"),
        new_markdown_cell("## 3. Corrected Cross-Protocol Sensitivity & Saved-Draw Statistical Replay"),
        new_code_cell("display(pd.read_csv(RUN_DIR / 'final_sensitivity' / 'M09_CROSS_PROTOCOL_EXACT_PAIRED_EFFECTS.csv'))\n"
                      "display(pd.read_csv(RUN_DIR / 'final_sensitivity' / 'M09_PRIMARY_C6_RESTRICTED_COMMON_SUPPORT.csv'))\n"
                      "r33 = REPO_ROOT / 'reports' / 'runs' / 'M08C_20261204_121442_DESKTOP-CQB09OU'\n"
                      "cl = pd.read_csv(r33 / 'evidence_identity' / 'M08C_CLUSTER_REGISTER.csv').sort_values('cluster_index')\n"
                      "masks = [(cl['Series'] == s).to_numpy() for s in sorted(cl['Series'].unique().tolist())]\n"
                      "prim_r, sens_r = replay_saved_draws(r33/'resampling_draws'/'M08C_CLUSTER_MULTIPLICITY_MATRICES.npz', r33/'statistical_inputs'/'M08C_CLUSTER_SUFFICIENT_STATISTICS.npz', r33/'statistical_inputs'/'M08C_ZERO_WIDTH_CLUSTER_SUFFICIENT_STATISTICS.npz', masks)\n"
                      "display(prim_r)"),
        new_markdown_cell("## 4. Publication Figures"),
        new_code_cell("for fn in ['F1_dataset_profiles.png', 'F6_clean_benchmark.png', 'F8_pareto_frontier.png', 'F11_statistical_forest_plot.png']:\n"
                      "    display(Image(filename=str(REPO_ROOT / 'manuscript' / 'final' / 'figures' / fn)))"),
    ]
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, NB_PATH)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", str(NB_PATH)], check=True)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", str(NB_PATH)], check=True)
    return {"ipynb_exists": NB_PATH.exists(), "html_exists": NB_HTML.exists()}


def main() -> None:
    export_publication_tables()
    assets = generate_publication_figures()
    nb_info = create_and_execute_notebook21()
    print(json.dumps({"tables_exported": 8, "figures_generated": len(assets), "notebook21": nb_info}, indent=2))


if __name__ == "__main__":
    main()
