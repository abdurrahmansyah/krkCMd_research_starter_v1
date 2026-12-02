"""Run 24 (M08A-R) Corrective Figures (PNG+SVG) & Analysis-Only Notebook (11_M08AR)."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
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
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AR_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    rec_df = pd.read_csv(run_dir / "roster_reconciliation" / "M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv")
    agg_df = pd.read_csv(run_dir / "corrected_metrics" / "M08AR_PIPELINE_AGGREGATE_METRICS.csv")
    t1_df = pd.read_csv(run_dir / "corrected_rankings" / "M08AR_CORRECTED_TRACK_I_LEADERBOARD.csv")
    t2_df = pd.read_csv(run_dir / "corrected_rankings" / "M08AR_CORRECTED_TRACK_II_LEADERBOARD.csv")
    unauth_df = pd.read_csv(run_dir / "corrected_rankings" / "M08AR_UNAUTHORIZED_PIPELINE_DESCRIPTIVE_RESULTS.csv")
    raw_cond = pd.read_csv(run_dir / "corrected_metrics" / "M08AR_RAW_POOLED_CONDITION_METRICS.csv")
    g08_df = pd.read_csv(run_dir / "reload_audit" / "M08AR_G08_FAILURE_REGISTER.csv")
    pa_df = pd.read_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_A.csv")
    pb_df = pd.read_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_B.csv")
    pc_df = pd.read_csv(run_dir / "corrected_pareto" / "M08AR_CORRECTED_PARETO_FRONTIER_C.csv")
    pobs_df = pd.read_csv(run_dir / "corrected_pareto" / "M08AR_ACTUAL_OBSERVED_PARETO_FRONTIER.csv")

    # 1. Roster Reconciliation Counts
    counts = rec_df["definition_reconciliation_status"].value_counts()
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh(counts.index, counts.values, color="#1f77b4")
    ax.set_xlabel("Pipeline Count")
    ax.set_title("M08A-R Approved vs Actual Roster Reconciliation")
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig01_roster_reconciliation")

    # 2. G08 Reload Discrepancies
    fig, ax = plt.subplots(figsize=(7.5, 4.0))
    labels = [f"{r['pipeline_id'].split('__')[0]} f{r['fold_id']}" for _, r in g08_df.iterrows()]
    vals = g08_df["recomputed_max_diff_um"].to_numpy(dtype=float)
    ax.bar(labels, vals, color="#d62728")
    ax.axhline(1e-5, color="black", linestyle="--", label="M08A Universal Tolerance (1e-5 um)")
    ax.set_yscale("log")
    ax.set_ylabel("Max Reload Probe Diff (um, log)")
    ax.set_title("Preserved Historical G08 Reload Failures")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig02_g08_reload_discrepancies")

    # 3. Raw vs Nonnegative Mean Corrupted MAE (Top 10)
    top10 = agg_df.sort_values("raw_mean_corrupted_mae_um").head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(top10))
    w = 0.36
    ax.bar(x - w / 2, top10["raw_mean_corrupted_mae_um"], width=w, label="RAW Mean Corrupted MAE (Primary)", color="#1f77b4")
    ax.bar(x + w / 2, top10["nonneg_mean_corrupted_mae_um"], width=w, label="NONNEGATIVE Mean Corrupted MAE (Secondary)", color="#ff7f0e")
    ax.set_xticks(x)
    ax.set_xticklabels(top10["pipeline_id"], rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("MAE (um)")
    ax.set_title("Raw vs Nonnegative Mean Corrupted MAE (Policy Separation Erratum)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig03_raw_vs_nonneg_corrupted_mae")

    # 4. Corrected Track I & Track II Leaderboards
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.2))
    for ax, df, title in [
        (axes[0], t1_df, "Corrected Track I (Complete Approved Baselines, RAW)"),
        (axes[1], t2_df, "Corrected Track II (Available Approved Finalists, RAW)"),
    ]:
        y = np.arange(len(df))
        ax.barh(y - 0.18, df["raw_clean_mae_um"], height=0.35, label="RAW Clean MAE", color="#2ca02c")
        ax.barh(y + 0.18, df["raw_mean_corrupted_mae_um"], height=0.35, label="RAW Mean Corrupted MAE", color="#d62728", alpha=0.85)
        ax.set_yticks(y)
        ax.set_yticklabels([f"{r['approved_role']} {r['pipeline_id']}" for _, r in df.iterrows()], fontsize=8)
        ax.invert_yaxis()
        ax.set_xlabel("MAE (um)")
        ax.set_title(title, fontsize=9.5)
        ax.legend(fontsize=8)
        ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig04_corrected_track_i_and_ii_leaderboards")

    # 5. Unauthorized Substitutes (Explicitly Separate)
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    y = np.arange(len(unauth_df))
    ax.barh(y - 0.18, unauth_df["raw_clean_mae_um"], height=0.35, label="RAW Clean MAE", color="#9467bd")
    ax.barh(y + 0.18, unauth_df["raw_mean_corrupted_mae_um"], height=0.35, label="RAW Mean Corrupted MAE", color="#8c564b")
    ax.set_yticks(y)
    ax.set_yticklabels(unauth_df["pipeline_id"], fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlabel("MAE (um)")
    ax.set_title("Unauthorized Substitute Pipelines (Exploratory Protocol Deviation Only)")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig05_unauthorized_substitutes_separate")

    # 6. Corrected Pareto Frontiers (A, B, C, and Observed 20)
    fig, axes = plt.subplots(2, 2, figsize=(13, 9.5))
    for ax, df, title in [
        (axes[0, 0], pa_df, "Frontier A: Approved Complete Track I Baselines (RAW)"),
        (axes[0, 1], pb_df, "Frontier B: Available Approved Track II Finalists (RAW)"),
        (axes[1, 0], pc_df, "Frontier C: Approved Complete Integrated (RAW)"),
        (axes[1, 1], pobs_df, "Actual Observed 20 Complete Pipelines Frontier (RAW)"),
    ]:
        non_p = df.loc[~df["is_pareto_efficient"]]
        par = df.loc[df["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
        ax.scatter(non_p["raw_clean_mae_um"], non_p["raw_mean_corrupted_mae_um"], color="#7f7f7f", alpha=0.65, label="Dominated")
        ax.scatter(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", s=60, zorder=4, label="Pareto Efficient")
        ax.plot(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", linestyle="--")
        for _, r in par.iterrows():
            ax.annotate(r["pipeline_id"].split("__")[0] + ("*" if "RP05" in r["pipeline_id"] else ""), (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), fontsize=7.5, xytext=(3, 3), textcoords="offset points")
        ax.set_xlabel("RAW Clean MAE (um)")
        ax.set_ylabel("RAW Mean Corrupted MAE (um)")
        ax.set_title(title, fontsize=9.5)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
    _save_fig(fig, fig_dir / "fig06_corrected_pareto_frontiers")

    # 7. Zero-width vs Positive-width (RAW)
    top_zw = agg_df.sort_values("raw_mean_corrupted_mae_um").head(12)
    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(top_zw))
    ax.bar(x - 0.18, top_zw["raw_zw_mean_corrupted_mae_um"], width=0.35, label="Zero-Width RAW Mean Corrupted MAE (n=4,900)", color="#9467bd")
    ax.bar(x + 0.18, top_zw["raw_pw_mean_corrupted_mae_um"], width=0.35, label="Positive-Width RAW Mean Corrupted MAE (n=14,198)", color="#17becf")
    ax.set_xticks(x)
    ax.set_xticklabels(top_zw["pipeline_id"], rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("RAW MAE (um)")
    ax.set_title("Zero-Width vs Positive-Width RAW Corrupted MAE")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig07_zero_vs_positive_width_raw")

    # 8. Raw Condition Heatmap
    comp_raw = raw_cond.loc[raw_cond["is_complete_19098"]]
    piv = comp_raw.pivot(index="pipeline_id", columns="condition_id", values="mae_um")
    cols_order = ["CLEAN"] + sorted([c for c in piv.columns if c != "CLEAN"])
    piv = piv[cols_order].loc[agg_df.sort_values("raw_mean_corrupted_mae_um")["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(14, 7.5))
    im = ax.imshow(np.log1p(piv.to_numpy(dtype=float)), aspect="auto", cmap="viridis")
    ax.set_xticks(np.arange(len(cols_order)))
    ax.set_xticklabels(cols_order, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8)
    ax.set_title("Corrected RAW Condition-by-Pipeline MAE Heatmap (log1p(MAE um))")
    fig.colorbar(im, ax=ax, label="log1p(RAW MAE um)")
    _save_fig(fig, fig_dir / "fig08_raw_condition_heatmap")

    # Build analysis-only notebook 11_M08AR
    nb_path = REPO_ROOT / "notebooks" / "11_M08AR_protocol_reconciliation_and_corrected_analysis.ipynb"
    html_path = REPO_ROOT / "notebooks" / "11_M08AR_protocol_reconciliation_and_corrected_analysis.html"

    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Run 24 (M08A-R) — Read-Only Protocol Reconciliation, Metric Correction & Reproducibility Closure\n",
                "\n",
                f"- Corrective Run ID: `{active['run_id']}`\n",
                f"- Parent Run ID: `{active['parent_run_id']}` (`PARTIAL_WITH_PROTOCOL_DEVIATION`)\n",
                "- Scope: Read-only audit & recomputation (`0` new fits, `0` new inferences, `0` new reload probes).\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [{"name": "stdout", "output_type": "stream", "text": [rec_df[["actual_pipeline_id", "approved_role", "definition_reconciliation_status", "procedure_identity_status"]].to_string(index=False) + "\n"]}],
            "source": [
                "import pandas as pd\n",
                f"rec = pd.read_csv(r'{run_dir / 'roster_reconciliation' / 'M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv'}')\n",
                "print(rec[['actual_pipeline_id','approved_role','definition_reconciliation_status','procedure_identity_status']].to_string(index=False))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [{"name": "stdout", "output_type": "stream", "text": [pobs_df[["pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "is_pareto_efficient"]].to_string(index=False) + "\n"]}],
            "source": [
                f"pobs = pd.read_csv(r'{run_dir / 'corrected_pareto' / 'M08AR_ACTUAL_OBSERVED_PARETO_FRONTIER.csv'}')\n",
                "print(pobs[['pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um','is_pareto_efficient']].to_string(index=False))\n",
            ],
        },
    ]
    nb_obj = {
        "cells": cells,
        "metadata": {"kernelspec": {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}, "language_info": {"name": "python", "version": "3.11"}},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    nb_path.write_text(json.dumps(nb_obj, indent=2), encoding="utf-8")

    # Export HTML
    html_body = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>11_M08AR Protocol Reconciliation & Corrected Analysis</title>
<style>body{{font-family:Arial,sans-serif;max-width:1150px;margin:24px auto;padding:0 16px;}} table{{border-collapse:collapse;width:100%;margin:16px 0;}} th,td{{border:1px solid #ccc;padding:6px 8px;font-size:12.5px;}} th{{background:#f4f4f4;}}</style>
</head><body>
<h1>Run 24 (M08A-R) — Protocol Reconciliation &amp; Corrected Analysis</h1>
<p><b>Run ID:</b> {active['run_id']} | <b>Parent:</b> {active['parent_run_id']} (<code>PARTIAL_WITH_PROTOCOL_DEVIATION</code>)</p>
<h2>Approved vs Actual Roster Reconciliation</h2>
{rec_df[['actual_pipeline_id','approved_role','definition_reconciliation_status','procedure_identity_status','eligible_for_approved_primary']].to_html(index=False)}
<h2>Corrected Track I Leaderboard (RAW Primary)</h2>
{t1_df[['approved_role','pipeline_id','raw_clean_mae_um','raw_clean_ccc','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um','raw_worst_condition_id']].to_html(index=False)}
<h2>Corrected Track II Leaderboard (Available Approved, RAW Primary)</h2>
{t2_df[['approved_role','pipeline_id','raw_clean_mae_um','raw_clean_ccc','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um','raw_worst_condition_id']].to_html(index=False)}
<h2>Observed 20-Pipeline Pareto Frontier (RAW Primary)</h2>
{pobs_df.loc[pobs_df['is_pareto_efficient'], ['pipeline_id','approved_role','definition_reconciliation_status','raw_clean_mae_um','raw_mean_corrupted_mae_um']].to_html(index=False)}
</body></html>"""
    html_path.write_text(html_body, encoding="utf-8")
    shutil.copy2(nb_path, run_dir / "notebook" / nb_path.name)
    shutil.copy2(html_path, run_dir / "notebook" / html_path.name)

    print(json.dumps({"figures": sorted(f.name for f in fig_dir.iterdir()), "notebook": str(nb_path), "html": str(html_path)}, indent=2))


if __name__ == "__main__":
    main()
