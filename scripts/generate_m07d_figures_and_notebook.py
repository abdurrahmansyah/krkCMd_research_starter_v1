"""Run 22 (M07D): Generate publication figures (PNG + SVG) and execute/export analysis-only notebook."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
M07D_DIR = sorted((ROOT / "reports" / "runs").glob("M07D_*"))[-1]
METRICS_DIR = M07D_DIR / "metrics"
FIG_DIR = M07D_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
NB_PATH = ROOT / "notebooks" / "09_M07D_controlled_augmentation_attribution_analysis.ipynb"
HTML_PATH = ROOT / "notebooks" / "09_M07D_controlled_augmentation_attribution_analysis.html"

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 300, "font.size": 9,
    "axes.titlesize": 10.5, "axes.labelsize": 9, "axes.grid": True, "grid.alpha": 0.25,
})


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)


def generate_figures() -> list[str]:
    saved = []
    cd = pd.read_csv(METRICS_DIR / "M07D_CLEAN_DUPLICATION_COMPARISONS.csv")
    div = pd.read_csv(METRICS_DIR / "M07D_AUGMENTATION_DIVERSITY_COMPARISONS.csv")
    dec = pd.read_csv(METRICS_DIR / "M07D_CONTRAST_DECOMPOSITION.csv")
    um = pd.read_csv(METRICS_DIR / "M07D_UPDATE_MATCHED_COMPARISONS.csv")
    dur = pd.read_csv(METRICS_DIR / "M07D_AU04_DURATION_COMPARISONS.csv")
    agg = pd.read_csv(METRICS_DIR / "M07D_VARIANT_AGGREGATE_METRICS.csv")
    fc = pd.read_csv(METRICS_DIR / "M07D_PARETO_FRONTIER_C.csv")
    fb = pd.read_csv(METRICS_DIR / "M07D_PARETO_FRONTIER_B.csv")

    # 1. Clean Duplication Contrast (CD01 - AU00)
    fig, ax = plt.subplots(figsize=(8.2, 4.6))
    x = np.arange(len(cd))
    ax.bar(x - 0.18, cd["delta_clean_mae_um"], width=0.35, label="Δ Clean MAE (µm)", color="#1f77b4")
    ax.bar(x + 0.18, cd["delta_corr_mae_um"], width=0.35, label="Δ Mean Corrupted MAE (µm)", color="#ff7f0e")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(cd["pipeline_family"], rotation=15, ha="right")
    ax.set_ylabel("MAE Difference (CD01 − AU00, µm)")
    ax.set_title("1. Clean Duplication Effect (CD01 − AU00)")
    ax.legend()
    save_fig(fig, "fig01_m07d_clean_duplication_contrast")
    saved.append("fig01_m07d_clean_duplication_contrast")

    # 2. Augmentation Diversity Contrast (AU04 - CD01)
    fig, ax = plt.subplots(figsize=(8.2, 4.6))
    x = np.arange(len(div))
    ax.bar(x - 0.18, div["delta_clean_mae_um"], width=0.35, label="Δ Clean MAE (µm)", color="#d62728")
    ax.bar(x + 0.18, div["delta_corr_mae_um"], width=0.35, label="Δ Mean Corrupted MAE (µm)", color="#2ca02c")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(div["pipeline_family"], rotation=15, ha="right")
    ax.set_ylabel("MAE Difference (AU04 − CD01, µm)")
    ax.set_title("2. Augmentation Diversity Effect at Matched 2N Size (AU04 − CD01)")
    ax.legend()
    save_fig(fig, "fig02_m07d_augmentation_diversity_contrast")
    saved.append("fig02_m07d_augmentation_diversity_contrast")

    # 3. Contrast Decomposition (Total = CD01 + Diversity)
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    x = np.arange(len(dec))
    ax.bar(x - 0.25, cd["delta_corr_mae_um"], width=0.24, label="CD01 − AU00", color="#aec7e8")
    ax.bar(x, div["delta_corr_mae_um"], width=0.24, label="AU04 − CD01 (Diversity)", color="#2ca02c")
    ax.bar(x + 0.25, dec["total_delta_corr"], width=0.24, label="Total (AU04 − AU00)", color="#1f77b4")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(dec["pipeline_family"], rotation=15, ha="right")
    ax.set_ylabel("Δ Mean Corrupted MAE (µm)")
    ax.set_title("3. Descriptive Contrast Decomposition: Total = CD01 + Diversity")
    ax.legend()
    save_fig(fig, "fig03_m07d_contrast_decomposition")
    saved.append("fig03_m07d_contrast_decomposition")

    # 4. Update-Matched Comparison (AU04_UM01 vs AU00 & AU04 vs AU04_UM01)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    x = np.arange(len(um))
    ax.bar(x - 0.18, um["delta_corr_mae_um"], width=0.35, label="AU04_UM01 − AU00 (6,400 updates)", color="#2ca02c")
    ax.bar(x + 0.18, dur["delta_corr_mae_um"], width=0.35, label="AU04 − AU04_UM01 (12,800 vs 6,400)", color="#9467bd")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(um["pipeline_family"])
    ax.set_ylabel("Δ Mean Corrupted MAE (µm)")
    ax.set_title("4. Update-Matched Augmentation (50 ep) & Duration Effect (100 vs 50 ep)")
    ax.legend()
    save_fig(fig, "fig04_m07d_update_matched_and_duration")
    saved.append("fig04_m07d_update_matched_and_duration")

    # 5. Zero-width vs Positive-width in M07D
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    x = np.arange(len(agg))
    ax.bar(x - 0.18, agg["zw_mean_corrupted_mae_um"], width=0.35, label="Zero-Width Corrupted MAE (n=3,167)", color="#ff7f0e")
    ax.bar(x + 0.18, agg["pw_mean_corrupted_mae_um"], width=0.35, label="Positive-Width Corrupted MAE (n=9,049)", color="#1f77b4")
    ax.set_xticks(x); ax.set_xticklabels(agg["variant_id"], rotation=20, ha="right", fontsize=8)
    ax.set_ylabel("Mean Corrupted MAE (µm)")
    ax.set_title("5. M07D Zero-Width vs Positive-Width Corrupted MAE")
    ax.legend()
    save_fig(fig, "fig05_m07d_zero_vs_positive_width")
    saved.append("fig05_m07d_zero_vs_positive_width")

    # 6. Global Pareto Frontier C (54 unique variants)
    fig, ax = plt.subplots(figsize=(8.6, 5.6))
    for ph, col, lbl in [
        ("INHERITED_M07A", "#7f7f7f", "M07A (n=24)"),
        ("NEW_M07B", "#1f77b4", "M07B Augmented (n=17)"),
        ("NEW_M07CR_HY03", "#ff7f0e", "M07C-R HY03 (n=6)"),
        ("NEW_M07D", "#2ca02c", "M07D Controls (n=7)"),
    ]:
        sub = fc[fc["source_phase"] == ph]
        ax.scatter(sub["clean_mae_um"], sub["mean_corrupted_mae_um"], c=col, label=lbl, s=65, alpha=0.82)
    front_c = fc[fc["pareto_frontier_c"]].sort_values("clean_mae_um")
    ax.plot(front_c["clean_mae_um"], front_c["mean_corrupted_mae_um"], "k--", lw=1.3, label="Global Frontier C")
    for _, r in front_c.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]), xytext=(4, 3), textcoords="offset points", fontsize=7.2)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("6. Global Pareto Frontier C Across 54 Unique Development Variants")
    ax.legend(loc="upper right", fontsize=8)
    save_fig(fig, "fig06_m07d_global_pareto_frontier_c")
    saved.append("fig06_m07d_global_pareto_frontier_c")

    # 7. Pareto Frontier B (5 Ablation Families)
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    ax.scatter(fb["clean_mae_um"], fb["mean_corrupted_mae_um"], c="#1f77b4", s=70, alpha=0.8)
    front_b = fb[fb["pareto_frontier_b"]].sort_values("clean_mae_um")
    ax.plot(front_b["clean_mae_um"], front_b["mean_corrupted_mae_um"], "r--", lw=1.2, label="Frontier B")
    for _, r in front_b.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]), xytext=(4, 3), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("7. Pareto Frontier B Across 5 Matched Pipeline Families")
    ax.legend()
    save_fig(fig, "fig07_m07d_pareto_frontier_b")
    saved.append("fig07_m07d_pareto_frontier_b")

    # 8. Resource Comparison
    res = pd.read_csv(METRICS_DIR / "M07D_RESOURCE_COMPARISON.csv")
    rm = res.groupby("variant_id", as_index=False)["total_elapsed_sec"].mean().sort_values("total_elapsed_sec")
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.barh(rm["variant_id"], rm["total_elapsed_sec"], color="#1f77b4")
    ax.set_xlabel("Mean Per-Fold Elapsed Time (s)")
    ax.set_title("8. M07D Mean Per-Fold Elapsed Runtime Across 7 Completed Variants")
    save_fig(fig, "fig08_m07d_runtime_comparison")
    saved.append("fig08_m07d_runtime_comparison")

    return saved


def build_and_execute_notebook() -> dict:
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# M07D — Controlled Augmentation Attribution, Reproducibility Closure & Final Candidate Selection\n\n",
            f"**Run ID:** `{M07D_DIR.name}`  \n",
            "**Note:** Analysis-only notebook consuming saved M07D and historical artifacts.\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "from pathlib import Path\nimport json\nimport pandas as pd\nfrom IPython.display import display, Image\n\n",
            f"M07D = Path('..').resolve() / 'reports' / 'runs' / '{M07D_DIR.name}'\n",
            "print('Recomputation:', json.loads((M07D / 'verification' / 'M07D_INDEPENDENT_METRIC_RECOMPUTATION.json').read_text()))\n",
            "display(pd.read_csv(M07D / 'schedule_audit' / 'M07D_UPDATE_MATCH_ELIGIBILITY_MATRIX.csv'))\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "display(pd.read_csv(M07D / 'metrics' / 'M07D_VARIANT_AGGREGATE_METRICS.csv'))\n",
            "display(pd.read_csv(M07D / 'metrics' / 'M07D_CLEAN_DUPLICATION_COMPARISONS.csv'))\n",
            "display(pd.read_csv(M07D / 'metrics' / 'M07D_AUGMENTATION_DIVERSITY_COMPARISONS.csv'))\n",
            "display(pd.read_csv(M07D / 'metrics' / 'M07D_CONTRAST_DECOMPOSITION.csv'))\n",
            "display(pd.read_csv(M07D / 'metrics' / 'M07D_UPDATE_MATCHED_COMPARISONS.csv'))\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "fc = pd.read_csv(M07D / 'metrics' / 'M07D_PARETO_FRONTIER_C.csv')\n",
            "print('=== Global Pareto Frontier C (54 unique variants) ===')\n",
            "display(fc[fc['pareto_frontier_c']].sort_values('clean_mae_um'))\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "for stem in ['fig01_m07d_clean_duplication_contrast', 'fig02_m07d_augmentation_diversity_contrast', 'fig03_m07d_contrast_decomposition', 'fig06_m07d_global_pareto_frontier_c']:\n",
            "    display(Image(filename=str(M07D / 'figures' / f'{stem}.png')))\n",
        ]},
    ]
    nb = {
        "cells": cells,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.11"}},
        "nbformat": 4, "nbformat_minor": 5,
    }
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    NB_PATH.write_text(json.dumps(nb, indent=2), encoding="utf-8")

    r1 = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", str(NB_PATH)], cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    r2 = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", str(NB_PATH), "--output-dir", str(NB_PATH.parent)], cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    return {"nb_exec_rc": r1.returncode, "html_rc": r2.returncode, "nb": str(NB_PATH), "html": str(HTML_PATH) if r2.returncode == 0 else None}


def main() -> None:
    figs = generate_figures()
    nb_res = build_and_execute_notebook()
    print(json.dumps({"figures": figs, "notebook": nb_res}, indent=2))


if __name__ == "__main__":
    main()
