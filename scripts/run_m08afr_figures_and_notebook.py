"""Run 27 (M08A-FR) Publication Figures (PNG + SVG) and Notebook 14 Execution + HTML Export."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat as nbf
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]


def _save_fig(fig, out_stem: Path) -> None:
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_stem.with_suffix(".png"), dpi=300, bbox_inches="tight")
    fig.savefig(out_stem.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt").read_text(encoding="utf-8").strip())
    fig_dir = run_dir / "figures"
    a_dir = run_dir / "analysis"

    # 1. G08 Numerical Gate Figure
    g08_rows = []
    for p in sorted((run_dir / "execution").glob("*/attempt_001/g08_verification.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        sid = p.parents[1].name
        val = d.get("synthetic_max_abs_diff_um") if d["model_id"] == "SG06" else d.get("context_max_abs_diff_um")
        g08_rows.append({"slot_id": sid, "model_id": d["model_id"], "max_diff": float(val), "tol": float(d["tolerance_um"]), "passed": d["passed"]})
    g08_df = pd.DataFrame(g08_rows)
    if len(g08_df):
        fig, ax = plt.subplots(figsize=(7.5, 4.0))
        colors = ["#2b8cbe" if p else "#de2d26" for p in g08_df["passed"]]
        ax.bar(g08_df["slot_id"], g08_df["max_diff"], color=colors)
        for i, r in g08_df.iterrows():
            ax.hlines(r["tol"], i - 0.35, i + 0.35, colors="#d95f02", linestyles="--", linewidth=1.5)
        ax.set_yscale("log")
        ax.set_ylabel("Max Abs Probe Diff (µm, log)")
        ax.set_title("M08A-FR G08 Numerical Repeatability vs Frozen Tolerance")
        ax.grid(axis="y", alpha=0.3)
        _save_fig(fig, fig_dir / "fig_m08afr_g08_numerical_gate")

    # 2. Integrated Track I Leaderboard
    t1 = pd.read_csv(a_dir / "M08AFR_INTEGRATED_TRACK_I_LEADERBOARD.csv").sort_values("raw_clean_mae_um")
    fig, ax = plt.subplots(figsize=(9.0, 5.2))
    y = np.arange(len(t1))
    ax.barh(y - 0.18, t1["raw_clean_mae_um"], height=0.35, label="CLEAN MAE (µm)", color="#1b9e77")
    ax.barh(y + 0.18, t1["raw_mean_corrupted_mae_um"], height=0.35, label="Mean Corrupted MAE (µm)", color="#7570b3")
    ax.set_yticks(y)
    ax.set_yticklabels(t1["pipeline_id"], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("RAW MAE (µm)")
    ax.set_title("M08A-FR Integrated Track I Leaderboard (CLEAN vs Mean Corrupted)")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig_m08afr_integrated_track_i_leaderboard")

    # 3. Integrated Pareto Frontier C
    pc = pd.read_csv(a_dir / "M08AFR_PARETO_FRONTIER_C.csv")
    fig, ax = plt.subplots(figsize=(8.0, 5.5))
    dom = pc.loc[~pc["is_pareto_efficient"]]
    eff = pc.loc[pc["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
    ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], c="#888888", alpha=0.65, label="Dominated")
    ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], c="#d95f02", s=75, zorder=4, label="Pareto Frontier C")
    ax.plot(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], "--", color="#d95f02", alpha=0.8)
    rec = pc.loc[pc["pipeline_id"].isin(["SG06__RP00__AU00", "FM03__RP00__AU00"])]
    for _, r in rec.iterrows():
        ax.scatter([r["raw_clean_mae_um"]], [r["raw_mean_corrupted_mae_um"]], s=110, facecolors="none", edgecolors="#1b9e77", linewidths=2.0, zorder=5)
        ax.annotate(r["pipeline_id"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), xytext=(5, 5), textcoords="offset points", fontsize=8)
    for _, r in eff.iterrows():
        ax.annotate(r["pipeline_id"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), xytext=(5, -8), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("RAW CLEAN MAE (µm)")
    ax.set_ylabel("RAW Mean Corrupted MAE (µm)")
    ax.set_title("M08A-FR Integrated Protocol B Pareto Frontier C")
    ax.legend()
    ax.grid(alpha=0.3)
    _save_fig(fig, fig_dir / "fig_m08afr_integrated_pareto_c")

    # 4. Condition Degradation Heatmap
    raw_cond = pd.read_csv(a_dir / "M08AFR_INTEGRATED_RAW_POOLED_CONDITION_METRICS.csv")
    piv = raw_cond.pivot(index="pipeline_id", columns="condition_id", values="mae_um")
    cols = ["CLEAN"] + sorted([c for c in piv.columns if c != "CLEAN"])
    piv = piv[cols].loc[pc.sort_values("raw_mean_corrupted_mae_um")["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(11.5, 6.5))
    im = ax.imshow(np.log10(np.maximum(piv.to_numpy(dtype=float), 1e-3)), aspect="auto", cmap="viridis")
    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels(cols, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(np.arange(len(piv.index)))
    ax.set_yticklabels(piv.index, fontsize=8)
    ax.set_title("M08A-FR Integrated 17-Condition RAW MAE (log10 µm)")
    fig.colorbar(im, ax=ax, label="log10(MAE µm)")
    _save_fig(fig, fig_dir / "fig_m08afr_condition_degradation_heatmap")

    # 5. Create & Execute Notebook 14 + Export HTML
    nb_dir = REPO_ROOT / "notebooks"
    nb_dir.mkdir(parents=True, exist_ok=True)
    nb_path = nb_dir / "14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb"
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# Notebook 14 — M08A-FR Protocol B Recovery & Integrated Closure\n\nReads verified Run 27 recovery artifacts and integrated Protocol B metrics."),
        nbf.v4.new_code_cell(
            f"from pathlib import Path\nimport json, pandas as pd\n"
            f"run_dir = Path(r'{run_dir}')\n"
            f"cov = pd.read_csv(run_dir / 'analysis' / 'M08AFR_INTEGRATED_PIPELINE_COVERAGE.csv')\n"
            f"display(cov)\n"
            f"pc = pd.read_csv(run_dir / 'analysis' / 'M08AFR_PARETO_FRONTIER_C.csv')\n"
            f"display(pc.loc[pc['is_pareto_efficient'], ['pipeline_id', 'approved_role', 'raw_clean_mae_um', 'raw_mean_corrupted_mae_um']])"
        ),
        nbf.v4.new_code_cell(
            "t1 = pd.read_csv(run_dir / 'analysis' / 'M08AFR_INTEGRATED_TRACK_I_LEADERBOARD.csv')\n"
            "t2 = pd.read_csv(run_dir / 'analysis' / 'M08AFR_INTEGRATED_TRACK_II_LEADERBOARD.csv')\n"
            "print('Track I rows:', len(t1), 'Track II rows:', len(t2))\n"
            "display(t1[['pipeline_id', 'raw_clean_mae_um', 'raw_mean_corrupted_mae_um', 'nonneg_clean_mae_um']].head(13))"
        ),
    ]
    nbf.write(nb, str(nb_path))

    py_exe = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", str(nb_path)], check=True)
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "html", "--output-dir", str(run_dir / "notebook"), str(nb_path)], check=True)
    print(f"Generated 4 PNG+SVG figures and executed {nb_path.name}")


if __name__ == "__main__":
    main()
