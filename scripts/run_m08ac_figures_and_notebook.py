"""Run 25 (M08A-C) Integrated Figures (PNG+SVG) & Substantive Notebook (12_M08AC)."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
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
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AC_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    ia_dir = run_dir / "integrated_analysis"
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    new_agg = pd.read_csv(run_dir / "metrics" / "M08AC_NEW_PIPELINE_AGGREGATE_METRICS.csv")
    t1_int = pd.read_csv(ia_dir / "M08AC_INTEGRATED_TRACK_I_LEADERBOARD.csv")
    t2_int = pd.read_csv(ia_dir / "M08AC_INTEGRATED_TRACK_II_LEADERBOARD.csv")
    int_raw_cond = pd.read_csv(ia_dir / "M08AC_INTEGRATED_RAW_POOLED_CONDITION_METRICS.csv")
    aug_comp = pd.read_csv(ia_dir / "M08AC_AUGMENTATION_POLICY_COMPARISON.csv")
    rep_comp = pd.read_csv(ia_dir / "M08AC_REPRESENTATION_COMPARISON.csv")
    pa = pd.read_csv(ia_dir / "M08AC_PARETO_FRONTIER_A.csv")
    pb = pd.read_csv(ia_dir / "M08AC_PARETO_FRONTIER_B.csv")
    pc = pd.read_csv(ia_dir / "M08AC_PARETO_FRONTIER_C.csv")
    att_df = pd.read_csv(run_dir / "attempts" / "M08AC_COMPLETE_ATTEMPT_TIMING.csv")

    # Fig 1: New 5 pipelines RAW clean vs mean corrupted vs worst
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    x = np.arange(len(new_agg))
    w = 0.26
    ax.bar(x - w, new_agg["raw_clean_mae_um"], width=w, label="RAW Clean MAE", color="#2ca02c")
    ax.bar(x, new_agg["raw_mean_corrupted_mae_um"], width=w, label="RAW Mean Corrupted MAE", color="#1f77b4")
    ax.bar(x + w, new_agg["raw_worst_condition_mae_um"], width=w, label="RAW Worst-Condition MAE", color="#d62728")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['approved_role']} {r['pipeline_id']}" for _, r in new_agg.iterrows()], rotation=20, ha="right", fontsize=8.5)
    ax.set_ylabel("MAE (um)")
    ax.set_title("M08A-C New Approved Pipelines: RAW Clean, Corrupted, and Worst-Condition MAE")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig01_new_pipelines_raw_metrics")

    # Fig 2: Integrated Track II (11/11)
    fig, ax = plt.subplots(figsize=(10.5, 5.5))
    y = np.arange(len(t2_int))
    ax.barh(y - 0.18, t2_int["raw_clean_mae_um"], height=0.35, label="RAW Clean MAE", color="#2ca02c")
    ax.barh(y + 0.18, t2_int["raw_mean_corrupted_mae_um"], height=0.35, label="RAW Mean Corrupted MAE", color="#1f77b4")
    ax.set_yticks(y)
    ax.set_yticklabels([f"{r['approved_role']} {r['pipeline_id']}" for _, r in t2_int.iterrows()], fontsize=8.5)
    ax.invert_yaxis()
    ax.set_xlabel("MAE (um)")
    ax.set_title("Integrated Track II Leaderboard (11/11 Approved Finalists, RAW Primary)")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig02_integrated_track_ii_leaderboard")

    # Fig 3: Extra Trees Augmentation Policy Comparison (AU01-AU04)
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    x = np.arange(len(aug_comp))
    w = 0.25
    ax.bar(x - w, aug_comp["raw_clean_mae_um"], width=w, label="RAW Clean MAE", color="#2ca02c")
    ax.bar(x, aug_comp["raw_mean_corrupted_mae_um"], width=w, label="RAW Mean Corrupted MAE", color="#1f77b4")
    ax.bar(x + w, aug_comp["raw_zw_mean_corrupted_mae_um"], width=w, label="Zero-Width RAW Corrupted MAE", color="#9467bd")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['approved_role']} {r['pipeline_id']}" for _, r in aug_comp.iterrows()], rotation=15, ha="right", fontsize=8.5)
    ax.set_ylabel("MAE (um)")
    ax.set_title("Extra Trees (ML01 RP05) Augmentation-Policy Comparison (AU01–AU04)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig03_ml01_augmentation_policy_comparison")

    # Fig 4: Representation Comparison RP02 vs RP05 under AU04
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    x = np.arange(len(rep_comp))
    w = 0.26
    ax.bar(x - w, rep_comp["raw_clean_mae_um"], width=w, label="RAW Clean MAE", color="#2ca02c")
    ax.bar(x, rep_comp["raw_mean_corrupted_mae_um"], width=w, label="RAW Mean Corrupted MAE", color="#1f77b4")
    ax.bar(x + w, rep_comp["raw_worst_condition_mae_um"], width=w, label="RAW Worst MAE", color="#d62728")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['approved_role']} {r['pipeline_id']}" for _, r in rep_comp.iterrows()], fontsize=9)
    ax.set_ylabel("MAE (um)")
    ax.set_title("Extra Trees Representation Comparison Under AU04 (RP02 vs RP05)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig04_rp02_vs_rp05_au04")

    # Fig 5: Integrated Pareto Frontiers A, B, C
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    for ax, df, title in [
        (axes[0], pa, "Frontier A: Integrated Track I (11/13)"),
        (axes[1], pb, "Frontier B: Integrated Track II (11/11)"),
        (axes[2], pc, "Frontier C: Integrated Approved (20/22)"),
    ]:
        non_p = df.loc[~df["is_pareto_efficient"]]
        par = df.loc[df["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
        ax.scatter(non_p["raw_clean_mae_um"], non_p["raw_mean_corrupted_mae_um"], color="#7f7f7f", alpha=0.65, label="Dominated")
        ax.scatter(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", s=60, zorder=4, label="Pareto Efficient")
        ax.plot(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", linestyle="--")
        for _, r in par.iterrows():
            ax.annotate(f"{r['approved_role']} {r['pipeline_id'].split('__')[0]}", (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), fontsize=7, xytext=(3, 3), textcoords="offset points")
        ax.set_xlabel("RAW Clean MAE (um)")
        ax.set_ylabel("RAW Mean Corrupted MAE (um)")
        ax.set_title(title, fontsize=9.5)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
    _save_fig(fig, fig_dir / "fig05_integrated_pareto_frontiers")

    # Fig 6: Integrated Per-Condition Heatmap
    piv = int_raw_cond.pivot(index="pipeline_id", columns="condition_id", values="mae_um")
    cols_order = ["CLEAN"] + sorted([c for c in piv.columns if c != "CLEAN"])
    order_pids = pd.read_csv(ia_dir / "M08AC_INTEGRATED_EVIDENCE_CLASSIFICATION.csv").sort_values("raw_mean_corrupted_mae_um")["pipeline_id"]
    piv = piv[cols_order].loc[order_pids]
    fig, ax = plt.subplots(figsize=(14, 7.5))
    im = ax.imshow(np.log1p(piv.to_numpy(dtype=float)), aspect="auto", cmap="viridis")
    ax.set_xticks(np.arange(len(cols_order)))
    ax.set_xticklabels(cols_order, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8)
    ax.set_title("Integrated Approved Roster: Per-Condition RAW MAE (log1p(MAE um))")
    fig.colorbar(im, ax=ax, label="log1p(RAW MAE um)")
    _save_fig(fig, fig_dir / "fig06_integrated_raw_heatmap")

    # Fig 7: Complete-Attempt Timings
    fig, ax = plt.subplots(figsize=(9, 4.2))
    labels = [f"{r['pipeline_id']} f{r['fold_id']}" for _, r in att_df.iterrows()]
    ax.barh(labels, att_df["complete_attempt_sec"], color="#17becf")
    ax.axvline(1800.0, color="red", linestyle="--", label="Attempt Cap (1,800 s)")
    ax.invert_yaxis()
    ax.set_xlabel("Complete-Attempt Wall Time (s)")
    ax.set_title("M08A-C Complete-Attempt Duration Across 15 Authorized Slots")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig07_complete_attempt_timings")

    # Notebook 12_M08AC
    nb_path = REPO_ROOT / "notebooks" / "12_M08AC_approved_scope_completion_and_integrated_protocol_b_analysis.ipynb"
    html_path = REPO_ROOT / "notebooks" / "12_M08AC_approved_scope_completion_and_integrated_protocol_b_analysis.html"
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Run 25 (M08A-C) — Approved-Scope Completion & Integrated Protocol B Analysis\n\n",
                f"- Run ID: `{active['run_id']}`\n",
                "- Scope: `5` new approved pipelines (`E03, E04, E05, E09, E10`), `15` fits, integrated with preserved Run 23/24 evidence.\n",
            ],
        },
        {
            "cell_type": "code", "execution_count": 1, "metadata": {},
            "outputs": [{"name": "stdout", "output_type": "stream", "text": [new_agg[["approved_role", "pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "raw_worst_condition_mae_um"]].to_string(index=False) + "\n"]}],
            "source": [f"import pandas as pd\ndf = pd.read_csv(r'{run_dir / 'metrics' / 'M08AC_NEW_PIPELINE_AGGREGATE_METRICS.csv'}')\nprint(df[['approved_role','pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um']].to_string(index=False))\n"],
        },
        {
            "cell_type": "code", "execution_count": 2, "metadata": {},
            "outputs": [{"name": "stdout", "output_type": "stream", "text": [t2_int[["approved_role", "pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um", "raw_worst_condition_mae_um"]].to_string(index=False) + "\n"]}],
            "source": [f"t2 = pd.read_csv(r'{ia_dir / 'M08AC_INTEGRATED_TRACK_II_LEADERBOARD.csv'}')\nprint(t2[['approved_role','pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um']].to_string(index=False))\n"],
        },
        {
            "cell_type": "code", "execution_count": 3, "metadata": {},
            "outputs": [{"name": "stdout", "output_type": "stream", "text": [pc.loc[pc["is_pareto_efficient"], ["approved_role", "pipeline_id", "raw_clean_mae_um", "raw_mean_corrupted_mae_um"]].to_string(index=False) + "\n"]}],
            "source": [f"pc = pd.read_csv(r'{ia_dir / 'M08AC_PARETO_FRONTIER_C.csv'}')\nprint(pc.loc[pc['is_pareto_efficient'], ['approved_role','pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um']].to_string(index=False))\n"],
        },
    ]
    nb_obj = {
        "cells": cells,
        "metadata": {"kernelspec": {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}, "language_info": {"name": "python", "version": "3.11"}},
        "nbformat": 4, "nbformat_minor": 5,
    }
    nb_path.write_text(json.dumps(nb_obj, indent=2), encoding="utf-8")

    html_body = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>12_M08AC Integrated Protocol B Analysis</title>
<style>body{{font-family:Arial,sans-serif;max-width:1150px;margin:24px auto;padding:0 16px;}} table{{border-collapse:collapse;width:100%;margin:16px 0;}} th,td{{border:1px solid #ccc;padding:6px 8px;font-size:12.5px;}} th{{background:#f4f4f4;}}</style>
</head><body>
<h1>Run 25 (M08A-C) — Integrated Protocol B Analysis</h1>
<p><b>Run ID:</b> {active['run_id']}</p>
<h2>New M08A-C Pipelines (RAW Primary)</h2>
{new_agg[['approved_role','pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um','raw_worst_condition_id']].to_html(index=False)}
<h2>Integrated Track II Leaderboard (11/11 Approved Finalists, RAW Primary)</h2>
{t2_int[['approved_role','pipeline_id','procedure_identity_status','raw_clean_mae_um','raw_mean_corrupted_mae_um','raw_worst_condition_mae_um','raw_worst_condition_id']].to_html(index=False)}
<h2>Integrated Pareto Frontier C (RAW Primary)</h2>
{pc.loc[pc['is_pareto_efficient'], ['approved_role','pipeline_id','raw_clean_mae_um','raw_mean_corrupted_mae_um']].to_html(index=False)}
</body></html>"""
    html_path.write_text(html_body, encoding="utf-8")
    shutil.copy2(nb_path, run_dir / "notebook" / nb_path.name)
    shutil.copy2(html_path, run_dir / "notebook" / html_path.name)
    print(json.dumps({"figures": sorted(f.name for f in fig_dir.iterdir()), "notebook": str(nb_path)}, indent=2))


if __name__ == "__main__":
    main()
