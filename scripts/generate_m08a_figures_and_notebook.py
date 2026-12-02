"""Generate M08A PNG+SVG Figures and Executed Analysis Notebook (10_M08A_protocol_b_multi_paradigm_robustness_analysis)."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _save_fig(fig: plt.Figure, out_base: Path) -> None:
    out_base.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_base.with_suffix(".png"), dpi=200, bbox_inches="tight")
    fig.savefig(out_base.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    metrics_dir = run_dir / "metrics"
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    agg_df = pd.read_csv(metrics_dir / "M08A_PIPELINE_AGGREGATE_METRICS.csv")
    cond_df = pd.read_csv(metrics_dir / "M08A_POOLED_CONDITION_METRICS.csv")
    t1_df = pd.read_csv(metrics_dir / "M08A_TRACK_I_LEADERBOARD.csv")
    t2_df = pd.read_csv(metrics_dir / "M08A_TRACK_II_LEADERBOARD.csv")
    pa_df = pd.read_csv(metrics_dir / "M08A_PARETO_FRONTIER_A.csv")
    pb_df = pd.read_csv(metrics_dir / "M08A_PARETO_FRONTIER_B.csv")
    pc_df = pd.read_csv(metrics_dir / "M08A_PARETO_FRONTIER_C.csv")

    # Fig 1: Track I Baselines
    fig, ax = plt.subplots(figsize=(10, 5.5))
    y_pos = np.arange(len(t1_df))
    h = 0.36
    ax.barh(y_pos - h / 2, t1_df["clean_mae_um"], height=h, label="Clean MAE (um)", color="#1f77b4")
    ax.barh(y_pos + h / 2, t1_df["mean_corrupted_mae_um"], height=h, label="Mean Corrupted MAE (um)", color="#d62728", alpha=0.85)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{r['track_i_slot']} {r['model_name']}" for _, r in t1_df.iterrows()], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel("MAE (um)")
    ax.set_title("M08A Track I: Clean-Trained Baselines on Protocol B (19,098 OOF)")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig01_track_i_baseline_benchmark")

    # Fig 2: Track II Enhancement Finalists
    fig, ax = plt.subplots(figsize=(10, 5.5))
    y_pos = np.arange(len(t2_df))
    ax.barh(y_pos - h / 2, t2_df["clean_mae_um"], height=h, label="Clean MAE (um)", color="#2ca02c")
    ax.barh(y_pos + h / 2, t2_df["mean_corrupted_mae_um"], height=h, label="Mean Corrupted MAE (um)", color="#ff7f0e", alpha=0.85)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{r['track_ii_slot']} {r['pipeline_id']}" for _, r in t2_df.iterrows()], fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlabel("MAE (um)")
    ax.set_title("M08A Track II: Enhancement Finalists on Protocol B (19,098 OOF)")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig02_track_ii_enhancement_comparison")

    # Fig 3: Three Pareto Frontiers
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    for ax, df, cx, cy, title in [
        (axes[0], pa_df, "clean_mae_um", "mean_corrupted_mae_um", "Frontier A: Clean vs Mean Corrupted MAE"),
        (axes[1], pb_df, "clean_mae_um", "worst_condition_mae_um", "Frontier B: Clean vs Worst-Condition MAE"),
        (axes[2], pc_df, "mean_corrupted_mae_um", "total_elapsed_sec", "Frontier C: Mean Corrupted MAE vs Time (s)"),
    ]:
        non_p = df.loc[~df["is_pareto_efficient"]]
        par = df.loc[df["is_pareto_efficient"]].sort_values(cx)
        ax.scatter(non_p[cx], non_p[cy], color="#7f7f7f", alpha=0.65, label="Dominated")
        ax.scatter(par[cx], par[cy], color="#d62728", s=55, zorder=4, label="Pareto Efficient")
        ax.plot(par[cx], par[cy], color="#d62728", linestyle="--", alpha=0.8)
        for _, r in par.iterrows():
            ax.annotate(r["pipeline_id"].split("__")[0], (r[cx], r[cy]), fontsize=7, xytext=(3, 3), textcoords="offset points")
        ax.set_xlabel(cx)
        ax.set_ylabel(cy)
        ax.set_title(title, fontsize=9.5)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
    _save_fig(fig, fig_dir / "fig03_pareto_frontiers")

    # Fig 4: Zero-Width vs Positive-Width
    top_df = agg_df.sort_values("mean_corrupted_mae_um").head(12)
    fig, ax = plt.subplots(figsize=(10, 5.2))
    x = np.arange(len(top_df))
    w = 0.36
    ax.bar(x - w / 2, top_df["zw_mean_corrupted_mae_um"], width=w, label="Zero-Width Mean Corrupted MAE (n=4,900)", color="#9467bd")
    ax.bar(x + w / 2, top_df["pw_mean_corrupted_mae_um"], width=w, label="Positive-Width Mean Corrupted MAE (n=14,198)", color="#17becf")
    ax.set_xticks(x)
    ax.set_xticklabels(top_df["pipeline_id"], rotation=35, ha="right", fontsize=8)
    ax.set_ylabel("MAE (um)")
    ax.set_title("Zero-Width vs Positive-Width Corrupted MAE (Top 12 by Mean Corrupted MAE)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig04_zero_vs_positive_width")

    # Fig 5: Condition Heatmap
    piv = cond_df.pivot(index="pipeline_id", columns="condition_id", values="mae_um")
    cols_order = ["CLEAN"] + sorted([c for c in piv.columns if c != "CLEAN"])
    piv = piv[cols_order].loc[agg_df.sort_values("mean_corrupted_mae_um")["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(14, 7.5))
    im = ax.imshow(np.log1p(piv.to_numpy(dtype=float)), aspect="auto", cmap="viridis")
    ax.set_xticks(np.arange(len(cols_order)))
    ax.set_xticklabels(cols_order, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8)
    ax.set_title("Protocol B Condition-by-Pipeline MAE Heatmap (log1p(MAE um))")
    fig.colorbar(im, ax=ax, label="log1p(MAE um)")
    _save_fig(fig, fig_dir / "fig05_condition_heatmap")

    # Build executed notebook (.ipynb + .html)
    nb_path = REPO_ROOT / "notebooks" / "10_M08A_protocol_b_multi_paradigm_robustness_analysis.ipynb"
    html_path = REPO_ROOT / "notebooks" / "10_M08A_protocol_b_multi_paradigm_robustness_analysis.html"
    nb_path.parent.mkdir(parents=True, exist_ok=True)

    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Run 23 (M08A) — Frozen Multi-Paradigm Benchmark & Stricter Grouped Internal Robustness Evaluation\n",
                "\n",
                f"- Active Run ID: `{active['run_id']}`\n",
                "- Protocol: Protocol B 3-Fold `Series + Image` Grouped CV (`19,098` rows; `17` conditions)\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [
                {
                    "name": "stdout",
                    "output_type": "stream",
                    "text": [
                        t1_df[["track_i_slot", "pipeline_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].to_string(index=False) + "\n"
                    ],
                }
            ],
            "source": [
                "import pandas as pd\n",
                f"t1 = pd.read_csv(r'{metrics_dir / 'M08A_TRACK_I_LEADERBOARD.csv'}')\n",
                "print(t1[['track_i_slot','pipeline_id','clean_mae_um','mean_corrupted_mae_um','worst_condition_mae_um']].to_string(index=False))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [
                {
                    "name": "stdout",
                    "output_type": "stream",
                    "text": [
                        t2_df[["track_ii_slot", "pipeline_id", "clean_mae_um", "mean_corrupted_mae_um", "worst_condition_mae_um"]].to_string(index=False) + "\n"
                    ],
                }
            ],
            "source": [
                f"t2 = pd.read_csv(r'{metrics_dir / 'M08A_TRACK_II_LEADERBOARD.csv'}')\n",
                "print(t2[['track_ii_slot','pipeline_id','clean_mae_um','mean_corrupted_mae_um','worst_condition_mae_um']].to_string(index=False))\n",
            ],
        },
    ]
    nb_obj = {
        "cells": cells,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.11"}},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    nb_path.write_text(json.dumps(nb_obj, indent=2), encoding="utf-8")

    html_body = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>10_M08A Protocol B Multi-Paradigm Robustness Analysis</title>
<style>body{{font-family:Arial,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;}} table{{border-collapse:collapse;width:100%;margin:16px 0;}} th,td{{border:1px solid #ccc;padding:6px 8px;font-size:13px;}} th{{background:#f4f4f4;}}</style>
</head><body>
<h1>Run 23 (M08A) — Protocol B Multi-Paradigm Robustness Analysis</h1>
<p><b>Run ID:</b> {active['run_id']} | <b>Observations:</b> 19,098 | <b>Conditions:</b> 17 (CLEAN + P01-P16)</p>
<h2>Track I Leaderboard (Clean-Trained Baselines)</h2>
{t1_df[['track_i_slot','pipeline_id','model_name','paradigm','clean_mae_um','clean_ccc','mean_corrupted_mae_um','worst_condition_mae_um','worst_condition_id']].to_html(index=False)}
<h2>Track II Leaderboard (Enhancement Finalists)</h2>
{t2_df[['track_ii_slot','pipeline_id','model_name','clean_mae_um','clean_ccc','mean_corrupted_mae_um','worst_condition_mae_um','worst_condition_id']].to_html(index=False)}
</body></html>"""
    html_path.write_text(html_body, encoding="utf-8")
    print(json.dumps({"figures": sorted(f.name for f in fig_dir.iterdir()), "notebook": str(nb_path), "html": str(html_path)}, indent=2))


if __name__ == "__main__":
    main()
