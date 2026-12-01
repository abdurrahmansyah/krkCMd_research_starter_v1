"""
scripts/generate_m07a_figures_and_notebook.py

Generate publication-oriented M07A figures (PNG + SVG) and create/execute/export
the analysis-only notebook 06_M07A_controlled_preprocessing_analysis.ipynb.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat as nbf
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.features.m07a_representations import apply_representation

VENV_PY = REPO_ROOT / ".venv" / "Scripts" / "python.exe"


def generate_figures(run_dir: Path) -> int:
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"figure.dpi": 150, "savefig.dpi": 200, "font.size": 9})

    agg_raw = pd.read_csv(run_dir / "metrics" / "M07A_OOF_AGGREGATE_RAW.csv")
    matched = pd.read_csv(run_dir / "metrics" / "M07A_MATCHED_RAW_BASELINE_COMPARISON.csv")
    g_pareto = pd.read_csv(run_dir / "metrics" / "M07A_GLOBAL_PARETO.csv")
    oof_cond = pd.read_csv(run_dir / "metrics" / "M07A_OOF_CONDITION_METRICS_RAW.csv")
    fold_eff = pd.read_csv(run_dir / "metrics" / "M07A_FOLD_LEVEL_REPRESENTATION_EFFECTS.csv")
    agree_df = pd.read_csv(run_dir / "metrics" / "M07A_MEASUREMENT_AGREEMENT.csv")
    tol_df = pd.read_csv(run_dir / "metrics" / "M07A_ANALYTICAL_TOLERANCE_RETENTION.csv")
    zw_df = pd.read_csv(run_dir / "metrics" / "M07A_ZERO_WIDTH_ANALYSIS.csv")
    eff_df = pd.read_csv(run_dir / "metrics" / "M07A_ACCURACY_ROBUSTNESS_EFFICIENCY.csv")
    meta_df = pd.read_csv(run_dir / "splits" / "M07A_OOF_METADATA_REFERENCE.csv")

    models = ["ML01", "ML05", "ML06", "DL03"]
    reps = ["RP00", "RP01", "RP02", "RP03", "RP04", "RP05"]

    # 1. Deterministic representation examples (fold 0 positive-width)
    f0 = np.load(run_dir / "authorized_data" / "fold_0_CLEAN.npz")
    X_f0 = f0["X"].astype(np.float32)
    f0_ids = f0["source_row_id"]
    m_f0 = meta_df.set_index("source_row_id").loc[f0_ids]
    p_idx = int(np.where(m_f0["MANwidth"].to_numpy() >= 100.0)[0][0])
    fig, axes = plt.subplots(2, 3, figsize=(13, 6.2), sharex=True)
    for ax, rc in zip(axes.ravel(), reps):
        xr = apply_representation(X_f0[p_idx : p_idx + 1], rc)[0]
        ax.plot(xr[:501], lw=1.1, label=rc if rc != "RP05" else "RP05 raw[:501]")
        if rc == "RP05":
            ax2 = ax.twinx()
            ax2.plot(xr[501:], lw=0.9, color="#e6550d", alpha=0.8, label="RP05 snv[501:]")
            ax2.set_ylabel("SNV")
        ax.set_title(rc)
        ax.grid(alpha=0.25)
    fig.suptitle(f"M07A Representations on Positive-Width Profile (source_row_id={f0_ids[p_idx]}, MANwidth={m_f0.iloc[p_idx]['MANwidth']:.1f} um)")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig01_m07a_representation_examples.png")
    plt.close(fig)

    # 2. Clean & Mean Corrupted MAE Matrices
    piv_c = agg_raw.pivot(index="model_id", columns="representation_code", values="clean_mae_um").loc[models, reps]
    piv_r = agg_raw.pivot(index="model_id", columns="representation_code", values="mean_corrupted_mae_um").loc[models, reps]
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.2))
    for ax, piv, title, vmax in [
        (axes[0], piv_c, "Pooled OOF Clean MAE (um, n=12,216)", 30),
        (axes[1], piv_r, "Pooled OOF Mean Corrupted MAE (um, 16 conds)", 50),
    ]:
        im = ax.imshow(piv.values, aspect="auto", cmap="YlGnBu", vmin=14, vmax=vmax)
        ax.set_xticks(range(len(reps)))
        ax.set_xticklabels(reps)
        ax.set_yticks(range(len(models)))
        ax.set_yticklabels(models)
        for i in range(len(models)):
            for j in range(len(reps)):
                v = piv.values[i, j]
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8, color="white" if v > (vmax * 0.72) else "black")
        ax.set_title(title)
        fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig02_m07a_clean_vs_corrupted_matrices.png")
    plt.close(fig)

    # 3. Matched RP00 Deltas
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    m_sub = matched[matched["representation_code"] != "RP00"]
    piv_dc = m_sub.pivot(index="representation_code", columns="model_id", values="delta_clean_mae_um")[models]
    piv_dr = m_sub.pivot(index="representation_code", columns="model_id", values="delta_mean_corrupted_mae_um")[models]
    piv_dc.plot(kind="bar", ax=axes[0])
    axes[0].axhline(0, color="black", lw=0.8)
    axes[0].set_ylabel("Delta Clean MAE vs RP00 (um)")
    axes[0].set_title("Clean Accuracy Change vs Matched RP00 (+ = worse)")
    piv_dr.plot(kind="bar", ax=axes[1])
    axes[1].axhline(0, color="black", lw=0.8)
    axes[1].set_ylabel("Delta Mean Corrupted MAE vs RP00 (um)")
    axes[1].set_title("Mean Corrupted MAE Change vs Matched RP00 (- = better)")
    fig.tight_layout()
    fig.savefig(fig_dir / "fig03_m07a_matched_rp00_deltas.png")
    fig.savefig(fig_dir / "fig03_m07a_matched_rp00_deltas.svg")
    plt.close(fig)

    # 4. Global & Within-Model Pareto
    fig, ax = plt.subplots(figsize=(8.5, 5.8))
    colors = {"ML01": "#1f77b4", "ML05": "#2ca02c", "ML06": "#ff7f0e", "DL03": "#9467bd"}
    for mid in models:
        sub = g_pareto[g_pareto["model_id"] == mid]
        ax.scatter(sub["clean_mae_um"], sub["mean_corrupted_mae_um"], s=65, color=colors[mid], label=mid, alpha=0.85)
        for _, r in sub.iterrows():
            ax.annotate(r["representation_code"], (r["clean_mae_um"] + 0.18, r["mean_corrupted_mae_um"] + 0.22), fontsize=7.5)
    gf = g_pareto[g_pareto["global_pareto"]].sort_values("clean_mae_um")
    ax.plot(gf["clean_mae_um"], gf["mean_corrupted_mae_um"], "r--o", lw=1.6, ms=8, fillstyle="none", label="Global Pareto Frontier")
    ax.set_xlabel("Pooled OOF Clean Raw MAE (um, n=12,216)")
    ax.set_ylabel("Pooled OOF Mean Corrupted Raw MAE (um, 16 conds)")
    ax.set_title("M07A Global Pareto Frontier: Clean Accuracy vs Robustness")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(fig_dir / "fig04_m07a_global_and_within_pareto.png")
    fig.savefig(fig_dir / "fig04_m07a_global_and_within_pareto.svg")
    plt.close(fig)

    # 5. Condition-level MAE Heatmap for DL03 & ML01
    conds = [c for c in oof_cond["condition_id"].unique() if c != "CLEAN"]
    fig, axes = plt.subplots(2, 1, figsize=(13, 7.5), sharex=True)
    for ax, mid in zip(axes, ["ML01", "DL03"]):
        sub = oof_cond[(oof_cond["model_id"] == mid) & (oof_cond["condition_id"] != "CLEAN")]
        piv = sub.pivot(index="representation_code", columns="condition_id", values="mae_um").loc[reps, conds]
        im = ax.imshow(piv.values, aspect="auto", cmap="YlOrRd", vmin=15, vmax=110)
        ax.set_yticks(range(len(reps)))
        ax.set_yticklabels(reps)
        ax.set_title(f"{mid} Pooled OOF MAE (um) Across 16 Perturbations")
        fig.colorbar(im, ax=ax)
    axes[1].set_xticks(range(len(conds)))
    axes[1].set_xticklabels(conds, rotation=45, ha="right", fontsize=8)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig05_m07a_condition_heatmap_dl03_ml01.png")
    plt.close(fig)

    # 6. Brightness & Contrast Sensitivity Curves (DL03)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    b_conds = ["P08_bright_m40", "P01_bright_m20", "CLEAN", "P02_bright_p20", "P09_bright_p40"]
    b_x = [-40, -20, 0, 20, 40]
    c_conds = ["P10_contrast_06", "P03_contrast_08", "CLEAN", "P04_contrast_12"]
    c_x = [0.6, 0.8, 1.0, 1.2]
    for rc in reps:
        yb = [float(oof_cond[(oof_cond["variant_id"] == f"DL03__{rc}") & (oof_cond["condition_id"] == c)]["mae_um"].iloc[0]) for c in b_conds]
        yc = [float(oof_cond[(oof_cond["variant_id"] == f"DL03__{rc}") & (oof_cond["condition_id"] == c)]["mae_um"].iloc[0]) for c in c_conds]
        axes[0].plot(b_x, yb, marker="o", label=rc)
        axes[1].plot(c_x, yc, marker="o", label=rc)
    axes[0].set_title("DL03 Brightness-Shift Sensitivity")
    axes[0].set_xlabel("Brightness Delta")
    axes[0].set_ylabel("Pooled OOF MAE (um)")
    axes[0].grid(alpha=0.25)
    axes[0].legend(fontsize=7)
    axes[1].set_title("DL03 Contrast-Scaling Sensitivity")
    axes[1].set_xlabel("Contrast Scale")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig06_m07a_brightness_contrast_noise_curves.png")
    plt.close(fig)

    # 7. Fold Consistency & Tolerance Retention
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.5))
    f_piv = fold_eff[fold_eff["representation_code"] == "RP02"].pivot(index="model_id", columns="fold_id", values="delta_mean_corrupted_mae_um").loc[models]
    f_piv.plot(kind="bar", ax=axes[0])
    axes[0].axhline(0, color="black", lw=0.8)
    axes[0].set_title("RP02 Corrupted MAE Gain Across All 3 Folds (um)")
    axes[0].set_ylabel("Delta Mean Corrupted MAE vs RP00 (um)")

    ret20 = tol_df[tol_df["condition_id"] != "CLEAN"].groupby(["model_id", "representation_code"])["within_20um_retention_pct"].mean().unstack().loc[models, reps]
    ret20.plot(kind="bar", ax=axes[1])
    axes[1].set_title("Mean +-20 um Tolerance Retention (%)")
    axes[1].set_ylabel("Retention (%)")
    axes[1].legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig07_m07a_fold_consistency_and_reliability.png")
    plt.close(fig)

    # 8. Zero-width (n=3,167) & Computational Efficiency
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.5))
    zw_piv = zw_df[zw_df["condition_id"] != "CLEAN"].groupby(["model_id", "representation_code"])["zero_raw_mae_um"].mean().unstack().loc[models, reps]
    zw_piv.plot(kind="bar", ax=axes[0])
    axes[0].set_title("Zero-Width (MANwidth=0, n=3,167) Mean Corrupted MAE")
    axes[0].set_ylabel("Zero-Width MAE (um)")
    axes[0].legend(fontsize=7, ncol=2)

    t_piv = eff_df.pivot(index="model_id", columns="representation_code", values="total_fit_sec").loc[models, reps]
    t_piv.plot(kind="bar", ax=axes[1])
    axes[1].set_title("3-Fold Total Fitting Time (sec) — RP05 Dim Cost")
    axes[1].set_ylabel("Total Fit Time (sec)")
    axes[1].legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig08_m07a_zero_width_and_efficiency.png")
    plt.close(fig)

    return len(list(fig_dir.glob("*.png")))


def build_and_execute_notebook(run_dir: Path) -> dict:
    nb_path = REPO_ROOT / "notebooks" / "06_M07A_controlled_preprocessing_analysis.ipynb"
    nb_out = run_dir / "notebook"
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}
    nb.metadata["language_info"] = {"name": "python", "version": "3.11"}

    cells = [
        nbf.v4.new_markdown_cell(
            f"# M07A — Controlled Brightness-Profile Preprocessing & Invariance Benchmark\n\n"
            f"- **Run ID:** `{run_dir.name}`\n- **Decisions:** `D-015A–J`\n- **Scope:** Analysis-only notebook consuming saved M07A OOF evidence (`4,984,128` rows)."
        ),
        nbf.v4.new_code_cell(
            f"from pathlib import Path\nimport json, pandas as pd\nfrom IPython.display import display, Image\nRUN_DIR = Path(r'{run_dir}')\nprint('M07A Run Dir:', RUN_DIR.name)"
        ),
        nbf.v4.new_markdown_cell("## 1. M06B Corrective Closure, Compatibility & Inner CV Verification"),
        nbf.v4.new_code_cell(
            "print(json.loads((RUN_DIR / 'historical_corrections' / 'M07A_M06B_MEMBERSHIP_RECONCILIATION.json').read_text(encoding='utf-8')))\n"
            "display(pd.read_csv(RUN_DIR / 'synthetic_tests' / 'M07A_MODEL_REPRESENTATION_COMPATIBILITY.csv'))\n"
            "display(pd.read_csv(RUN_DIR / 'splits' / 'M07A_INNER_CV_MEMBERSHIP_AUDIT.csv'))"
        ),
        nbf.v4.new_markdown_cell("## 2. Pooled OOF Performance, Matched RP00 Comparisons & Global Pareto"),
        nbf.v4.new_code_cell(
            "display(pd.read_csv(RUN_DIR / 'metrics' / 'M07A_OOF_AGGREGATE_RAW.csv'))\n"
            "display(pd.read_csv(RUN_DIR / 'metrics' / 'M07A_MATCHED_RAW_BASELINE_COMPARISON.csv'))\n"
            "display(pd.read_csv(RUN_DIR / 'metrics' / 'M07A_GLOBAL_PARETO.csv').query('global_pareto == True'))\n"
            "for fn in ['fig01_m07a_representation_examples.png', 'fig02_m07a_clean_vs_corrupted_matrices.png', 'fig03_m07a_matched_rp00_deltas.png', 'fig04_m07a_global_and_within_pareto.png']:\n"
            "    display(Image(filename=str(RUN_DIR / 'figures' / fn)))"
        ),
        nbf.v4.new_markdown_cell("## 3. Condition Sensitivity, Fold Consistency, Zero-Width & Recomputation"),
        nbf.v4.new_code_cell(
            "print(json.loads((RUN_DIR / 'verification' / 'M07A_METRIC_RECOMPUTATION.json').read_text(encoding='utf-8')))\n"
            "for fn in ['fig05_m07a_condition_heatmap_dl03_ml01.png', 'fig06_m07a_brightness_contrast_noise_curves.png', 'fig07_m07a_fold_consistency_and_reliability.png', 'fig08_m07a_zero_width_and_efficiency.png']:\n"
            "    display(Image(filename=str(RUN_DIR / 'figures' / fn)))"
        ),
    ]
    nb["cells"] = cells
    nb_path.write_text(nbf.writes(nb), encoding="utf-8")

    exec_proc = subprocess.run(
        [str(VENV_PY), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", str(nb_path),
         "--output", "06_M07A_controlled_preprocessing_analysis.executed.ipynb", "--output-dir", str(nb_out)],
        cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=180,
    )
    (nb_out / "M07A_NOTEBOOK_EXECUTION_LOG.txt").write_text(f"RC={exec_proc.returncode}\nSTDOUT:\n{exec_proc.stdout}\nSTDERR:\n{exec_proc.stderr}\n", encoding="utf-8")
    src_html = nb_out / "06_M07A_controlled_preprocessing_analysis.executed.ipynb"
    if not src_html.exists():
        src_html = nb_path
    html_proc = subprocess.run(
        [str(VENV_PY), "-m", "jupyter", "nbconvert", "--to", "html", str(src_html),
         "--output", "06_M07A_controlled_preprocessing_analysis.html", "--output-dir", str(nb_out)],
        cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=120,
    )
    return {"nb_execute_rc": exec_proc.returncode, "html_rc": html_proc.returncode}


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M07A_*"))[-1]
    n_figs = generate_figures(run_dir)
    nb_res = build_and_execute_notebook(run_dir)
    print(json.dumps({"figures": n_figs, "notebook": nb_res}, indent=2))


if __name__ == "__main__":
    main()
