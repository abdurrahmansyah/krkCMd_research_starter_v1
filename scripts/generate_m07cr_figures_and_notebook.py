"""Run 21 (M07C-R): Generate technical + scientific figures (PNG + SVG) and execute/export analysis-only notebook."""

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
M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]
FIG_DIR = M07CR_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
NB_PATH = ROOT / "notebooks" / "08_M07CR_HY03_custom_architecture_analysis.ipynb"
HTML_PATH = ROOT / "notebooks" / "08_M07CR_HY03_custom_architecture_analysis.html"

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

    # 1. Pooling matrix & windows
    win_df = pd.read_csv(M07CR_DIR / "architecture" / "M07CR_POOLING_WINDOW_REGISTER.csv")
    W = np.zeros((250, 8), dtype=float)
    for _, r in win_df.iterrows():
        W[int(r["start_inclusive"]):int(r["end_exclusive"]), int(r["bin_index"])] = 1.0 / float(r["width"])
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    im = ax.imshow(W.T, aspect="auto", cmap="Blues", interpolation="nearest")
    ax.set_xlabel("Input Spatial Position (0..249)")
    ax.set_ylabel("Output Bin (0..7)")
    ax.set_title("1. Equivalent Adaptive Pooling Matrix W [250 x 8] (Overlap=6 positions)")
    fig.colorbar(im, ax=ax, label="Weight (1/32)")
    save_fig(fig, "fig01_m07cr_pooling_matrix_and_windows")
    saved.append("fig01_m07cr_pooling_matrix_and_windows")

    # 2. Equivalence errors summary
    eq = json.loads((M07CR_DIR / "equivalence_tests" / "M07CR_POOLING_EQUIVALENCE_REPORT.json").read_text())
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    labels = ["CPU f64\nForward", "CPU f64\nGradient", "CUDA fp32\nForward", "CUDA fp32\nGradient"]
    vals = [
        max(eq["cpu_f64_max_fwd_diff"], 1e-16),
        max(eq["cpu_f64_max_grad_diff"], 1e-16),
        max(eq["cuda_fp32_max_fwd_diff"], 1e-16),
        max(eq["cuda_fp32_max_grad_diff"], 1e-16),
    ]
    ax.bar(labels, vals, color=["#1f77b4", "#2ca02c", "#ff7f0e", "#d62728"], width=0.5)
    ax.set_yscale("log")
    ax.axhline(1e-12, color="navy", ls="--", lw=1, label="CPU f64 atol (1e-12)")
    ax.axhline(1e-6, color="darkred", ls=":", lw=1, label="CUDA fp32 atol (1e-6)")
    ax.set_ylabel("Max Absolute Difference (log scale)")
    ax.set_title("2. Pooling Equivalence Verification (Zero Violations)")
    ax.legend()
    save_fig(fig, "fig02_m07cr_equivalence_errors")
    saved.append("fig02_m07cr_equivalence_errors")

    # 3. Runtime projection vs actual
    proj = pd.read_csv(M07CR_DIR / "synthetic_profiling" / "M07CR_RUNTIME_PROJECTION.csv")
    res = pd.read_csv(M07CR_DIR / "resource_logs" / "M07CR_RESOURCE_USAGE.csv")
    act_mean = res.groupby("variant_id", as_index=False)["runner_elapsed_sec"].mean()
    m_rt = proj.merge(act_mean, on="variant_id")
    x = np.arange(len(m_rt))
    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    ax.bar(x - 0.18, m_rt["est_total_with_25pct_headroom_sec"], width=0.35, label="Projected (w/ 25% headroom)", color="#aec7e8")
    ax.bar(x + 0.18, m_rt["runner_elapsed_sec"], width=0.35, label="Actual Mean Elapsed", color="#1f77b4")
    ax.set_xticks(x)
    ax.set_xticklabels(m_rt["variant_id"])
    ax.set_ylabel("Seconds per Fold")
    ax.set_title("3. Projected vs Actual Per-Fold Attempt Duration (Ceiling = 1,800 s)")
    ax.legend()
    save_fig(fig, "fig03_m07cr_runtime_projection_vs_actual")
    saved.append("fig03_m07cr_runtime_projection_vs_actual")

    # 4. Training loss curves
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    for vid in ["HY03-V01", "HY03-V02", "HY03-V03", "HY03-V04", "HY03-V05", "HY03-V06"]:
        h0 = pd.read_csv(M07CR_DIR / "training_history" / f"{vid}__fold_0__history.csv")
        ax.plot(h0["epoch"], h0["mse_std_weighted"], label=f"{vid} (fold 0)", lw=1.4)
    ax.set_xlabel("Epoch (Fixed 100)")
    ax.set_ylabel("Sample-Weighted Standardized MSE")
    ax.set_title("4. HY03 v1.1 Training Loss Curves (Fold 0, CUDA FP32)")
    ax.legend(ncol=2, fontsize=8)
    save_fig(fig, "fig04_m07cr_training_loss_curves")
    saved.append("fig04_m07cr_training_loss_curves")

    # 5. Pareto Frontier B (HY03 + 7 Anchors)
    fb = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_ANCHOR_PARETO.csv")
    fig, ax = plt.subplots(figsize=(8.4, 5.4))
    h_sub = fb[fb["source_phase"] == "NEW_M07CR_HY03"]
    a_sub = fb[fb["source_phase"] != "NEW_M07CR_HY03"]
    ax.scatter(a_sub["clean_mae_um"], a_sub["mean_corrupted_mae_um"], c="#1f77b4", marker="o", s=80, label="M07A/M07B Anchors")
    ax.scatter(h_sub["clean_mae_um"], h_sub["mean_corrupted_mae_um"], c="#d62728", marker="^", s=95, label="HY03 v1.1 (M07C-R)")
    front = fb[fb["pareto_frontier_b"]].sort_values("clean_mae_um")
    ax.plot(front["clean_mae_um"], front["mean_corrupted_mae_um"], "k--", lw=1.2, label="Global Pareto Frontier B")
    for _, r in fb.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]), xytext=(4, 3), textcoords="offset points", fontsize=7.2)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("5. HY03 v1.1 vs Principal M07A/M07B Anchors (Frontier B)")
    ax.legend()
    save_fig(fig, "fig05_m07cr_pareto_frontier_b")
    saved.append("fig05_m07cr_pareto_frontier_b")

    # 6. Condition-level MAE heatmap
    oc = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_OOF_CONDITION_METRICS_RAW.csv")
    piv = oc.pivot(index="condition_id", columns="variant_id", values="mae_um")
    fig, ax = plt.subplots(figsize=(8.0, 6.2))
    im = ax.imshow(piv.to_numpy(dtype=float), cmap="viridis_r", aspect="auto")
    ax.set_xticks(range(len(piv.columns)))
    ax.set_xticklabels(piv.columns, rotation=20, ha="right")
    ax.set_yticks(range(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8)
    for i in range(piv.shape[0]):
        for j in range(piv.shape[1]):
            v = piv.iloc[i, j]
            ax.text(j, i, f"{v:.1f}", ha="center", va="center", color="white" if v > 45 else "black", fontsize=7.2)
    fig.colorbar(im, ax=ax, label="OOF MAE (µm)")
    ax.set_title("6. HY03 v1.1 Condition-Level OOF MAE (µm)")
    save_fig(fig, "fig06_m07cr_condition_heatmap")
    saved.append("fig06_m07cr_condition_heatmap")

    # 7. Zero-width vs Positive-width
    zw = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_ZERO_WIDTH_ANALYSIS.csv")
    pw = pd.read_csv(M07CR_DIR / "metrics" / "M07CR_POSITIVE_WIDTH_ANALYSIS.csv")
    zw_c = zw[zw["condition_id"] != "CLEAN"].groupby("variant_id", as_index=False)["zero_raw_mae_um"].mean()
    pw_c = pw[pw["condition_id"] != "CLEAN"].groupby("variant_id", as_index=False)["pos_raw_mae_um"].mean()
    zp = zw_c.merge(pw_c, on="variant_id").set_index("variant_id")
    fig, ax = plt.subplots(figsize=(8.0, 4.6))
    zp.plot(kind="bar", ax=ax, width=0.72)
    ax.set_ylabel("Mean Corrupted MAE (µm)")
    ax.set_title("7. HY03 v1.1 Zero-Width (n=3,167) vs Positive-Width (n=9,049) Corrupted MAE")
    plt.setp(ax.get_xticklabels(), rotation=15, ha="right")
    save_fig(fig, "fig07_m07cr_zero_vs_positive_width")
    saved.append("fig07_m07cr_zero_vs_positive_width")

    return saved


def build_and_execute_notebook() -> dict:
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# M07C-R — Deterministic Equivalent Pooling Recovery & HY03 Evaluation\n\n",
            f"**Run ID:** `{M07CR_DIR.name}`  \n",
            "**Note:** Analysis-only notebook consuming saved M07C-R artifacts.\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "from pathlib import Path\nimport json\nimport pandas as pd\nfrom IPython.display import display, Image\n\n",
            f"M07CR = Path('..').resolve() / 'reports' / 'runs' / '{M07CR_DIR.name}'\n",
            "print('Equivalence Gate:', json.loads((M07CR / 'equivalence_tests' / 'M07CR_POOLING_EQUIVALENCE_GATE.json').read_text())['gate'])\n",
            "print('Recomputation:', json.loads((M07CR / 'verification' / 'M07CR_INDEPENDENT_METRIC_RECOMPUTATION.json').read_text()))\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "display(pd.read_csv(M07CR / 'metrics' / 'M07CR_OOF_AGGREGATE_RAW.csv'))\n",
            "display(pd.read_csv(M07CR / 'metrics' / 'M07CR_CONTROLLED_VARIANT_COMPARISONS.csv'))\n",
            "fb = pd.read_csv(M07CR / 'metrics' / 'M07CR_ANCHOR_PARETO.csv')\n",
            "display(fb[fb['pareto_frontier_b']].sort_values('clean_mae_um'))\n",
        ]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
            "for stem in ['fig01_m07cr_pooling_matrix_and_windows', 'fig02_m07cr_equivalence_errors', 'fig04_m07cr_training_loss_curves', 'fig05_m07cr_pareto_frontier_b']:\n",
            "    display(Image(filename=str(M07CR / 'figures' / f'{stem}.png')))\n",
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
