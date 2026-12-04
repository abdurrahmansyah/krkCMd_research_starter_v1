from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.run_m08a_preflight import capture_env_snapshot

ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU"
FIG_DIR = RUN_DIR / "figures"
SCI_DIR = RUN_DIR / "scientific_analysis"
MATCH_DIR = RUN_DIR / "matched_protocol_analysis"
LEDGER_DIR = RUN_DIR / "persistent_ledger"
PLAN_DIR = RUN_DIR / "future_planning"
FOR_REVIEW = ROOT / "for_review"
NB_PATH = ROOT / "notebooks" / "17_M08B2_loso_generalization_and_robustness_analysis.ipynb"
NB_HTML = ROOT / "notebooks" / "17_M08B2_loso_generalization_and_robustness_analysis.html"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save_fig(fig: plt.Figure, name: str) -> dict[str, str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png_path = FIG_DIR / f"{name}.png"
    svg_path = FIG_DIR / f"{name}.svg"
    fig.savefig(png_path, dpi=220, bbox_inches="tight")
    fig.savefig(svg_path, bbox_inches="tight")
    plt.close(fig)
    return {"png": str(png_path.relative_to(RUN_DIR)), "svg": str(svg_path.relative_to(RUN_DIR))}


def generate_figures() -> list[dict[str, str]]:
    obs = pd.read_csv(SCI_DIR / "M08B2_OBSERVATION_POOLED_RAW_METRICS.csv")
    sb = pd.read_csv(SCI_DIR / "M08B2_SERIES_BALANCED_RAW_METRICS.csv")
    pareto_c = pd.read_csv(SCI_DIR / "M08B2_PARETO_FRONTIER_C.csv")
    sb_pareto_c = pd.read_csv(SCI_DIR / "M08B2_SERIES_BALANCED_PARETO_FRONTIER_C.csv")
    series_df = pd.read_csv(SCI_DIR / "M08B2_SERIES_LEVEL_METRICS.csv")
    cond_df = pd.read_csv(SCI_DIR / "M08B2_CONDITION_LEVEL_METRICS.csv")
    tol_df = pd.read_csv(SCI_DIR / "M08B2_ANALYTICAL_TOLERANCE_METRICS.csv")
    m3 = pd.read_csv(MATCH_DIR / "M08B2_MATCHED_THREE_FOLD_COMPARISON.csv")
    m5 = pd.read_csv(MATCH_DIR / "M08B2_MATCHED_FIVE_FOLD_COMPARISON.csv")
    et = pd.read_csv(MATCH_DIR / "M08B2_EXTRA_TREES_ENHANCEMENT_CONTRASTS.csv")
    acct = pd.read_csv(LEDGER_DIR / "M08B2_COMPLETE_ATTEMPT_ACCOUNTING.csv")

    manifest: list[dict[str, str]] = []

    # 1. Observation-Pooled Pareto Frontier C
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    eff = pareto_c[pareto_c["is_pareto_efficient"]]
    dom = pareto_c[~pareto_c["is_pareto_efficient"]]
    ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], s=90, color="#64748b", label="Dominated", zorder=3)
    ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], s=130, color="#dc2626", marker="D", label="Pareto Frontier C", zorder=4)
    eff_sorted = eff.sort_values("raw_clean_mae_um")
    ax.plot(eff_sorted["raw_clean_mae_um"], eff_sorted["raw_mean_corrupted_mae_um"], "--", color="#dc2626", alpha=0.7)
    for _, row in pareto_c.iterrows():
        ax.annotate(f"{row['role_id']} ({row['pipeline_id'].split('__')[0]})", (row["raw_clean_mae_um"], row["raw_mean_corrupted_mae_um"]), xytext=(5, 4), textcoords="offset points", fontsize=8)
    ax.set_xlabel("Observation-Pooled Clean MAE (µm)")
    ax.set_ylabel("Observation-Pooled Mean Corrupted MAE (µm)")
    ax.set_title("M08B2 LOSO: Observation-Pooled Clean vs Corrupted MAE (Pareto C)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    manifest.append(save_fig(fig, "fig01_obs_pooled_pareto_c"))

    # 2. Series-Balanced Pareto Frontier C
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    eff = sb_pareto_c[sb_pareto_c["is_pareto_efficient"]]
    dom = sb_pareto_c[~sb_pareto_c["is_pareto_efficient"]]
    ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], s=90, color="#64748b", label="Dominated", zorder=3)
    ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], s=130, color="#2563eb", marker="D", label="Series-Balanced Pareto C", zorder=4)
    eff_sorted = eff.sort_values("raw_clean_mae_um")
    ax.plot(eff_sorted["raw_clean_mae_um"], eff_sorted["raw_mean_corrupted_mae_um"], "--", color="#2563eb", alpha=0.7)
    for _, row in sb_pareto_c.iterrows():
        ax.annotate(f"{row['role_id']} ({row['pipeline_id'].split('__')[0]})", (row["raw_clean_mae_um"], row["raw_mean_corrupted_mae_um"]), xytext=(5, 4), textcoords="offset points", fontsize=8)
    ax.set_xlabel("Series-Balanced Clean MAE (µm)")
    ax.set_ylabel("Series-Balanced Mean Corrupted MAE (µm)")
    ax.set_title("M08B2 LOSO: Series-Balanced Clean vs Corrupted MAE (Pareto C)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    manifest.append(save_fig(fig, "fig02_series_balanced_pareto_c"))

    # 3. Per-Series Held-Out Clean MAE Heatmap
    piv_clean = series_df.pivot(index="pipeline_id", columns="heldout_series", values="clean_mae_um").loc[obs["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    im = ax.imshow(piv_clean.values, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(piv_clean.columns)))
    ax.set_xticklabels(piv_clean.columns, rotation=20, ha="right")
    ax.set_yticks(range(len(piv_clean.index)))
    ax.set_yticklabels(piv_clean.index)
    for i in range(piv_clean.shape[0]):
        for j in range(piv_clean.shape[1]):
            ax.text(j, i, f"{piv_clean.values[i, j]:.2f}", ha="center", va="center", color="black", fontsize=8)
    fig.colorbar(im, ax=ax, label="Clean MAE (µm)")
    ax.set_title("M08B2 LOSO: Held-Out Series Clean MAE (µm)")
    manifest.append(save_fig(fig, "fig03_per_series_clean_mae_heatmap"))

    # 4. Per-Series Held-Out Mean Corrupted MAE Heatmap
    piv_corr = series_df.pivot(index="pipeline_id", columns="heldout_series", values="mean_corrupted_mae_um").loc[obs["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    im = ax.imshow(piv_corr.values, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(piv_corr.columns)))
    ax.set_xticklabels(piv_corr.columns, rotation=20, ha="right")
    ax.set_yticks(range(len(piv_corr.index)))
    ax.set_yticklabels(piv_corr.index)
    for i in range(piv_corr.shape[0]):
        for j in range(piv_corr.shape[1]):
            ax.text(j, i, f"{piv_corr.values[i, j]:.2f}", ha="center", va="center", color="black", fontsize=8)
    fig.colorbar(im, ax=ax, label="Mean Corrupted MAE (µm)")
    ax.set_title("M08B2 LOSO: Held-Out Series Mean Corrupted MAE (µm)")
    manifest.append(save_fig(fig, "fig04_per_series_corrupted_mae_heatmap"))

    # 5. Matched 3-fold vs 5-fold vs LOSO Generalization Gap
    merged_m = m3.merge(m5[["pipeline_id", "clean_5f_um", "corrupted_5f_um"]], on="pipeline_id", how="left")
    x = np.arange(len(merged_m))
    w = 0.25
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].bar(x - w, merged_m["clean_3f_um"], width=w, label="3-Fold (M08A/C/FR)")
    axes[0].bar(x, merged_m["clean_5f_um"].fillna(0), width=w, label="5-Fold (M08B1)")
    axes[0].bar(x + w, merged_m["clean_loso_um"], width=w, label="LOSO (M08B2)")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(merged_m["role_id"], rotation=25, ha="right")
    axes[0].set_ylabel("Clean MAE (µm)")
    axes[0].set_title("Clean MAE: 3-Fold vs 5-Fold vs LOSO")
    axes[0].legend()
    axes[0].grid(True, axis="y", alpha=0.3)

    axes[1].bar(x - w, merged_m["corrupted_3f_um"], width=w, label="3-Fold (M08A/C/FR)")
    axes[1].bar(x, merged_m["corrupted_5f_um"].fillna(0), width=w, label="5-Fold (M08B1)")
    axes[1].bar(x + w, merged_m["corrupted_loso_um"], width=w, label="LOSO (M08B2)")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(merged_m["role_id"], rotation=25, ha="right")
    axes[1].set_ylabel("Mean Corrupted MAE (µm)")
    axes[1].set_title("Corrupted MAE: 3-Fold vs 5-Fold vs LOSO")
    axes[1].legend()
    axes[1].grid(True, axis="y", alpha=0.3)
    manifest.append(save_fig(fig, "fig05_matched_protocol_generalization_gap"))

    # 6. Corruption Profile Across P01-P16
    raw_cond = cond_df[cond_df["prediction_policy"] == "RAW"].copy()
    piv_p = raw_cond.pivot(index="condition_id", columns="pipeline_id", values="mae_um")
    fig, ax = plt.subplots(figsize=(12, 6))
    for col in obs["pipeline_id"]:
        ax.plot(piv_p.index, piv_p[col], marker="o", markersize=4, label=col)
    ax.set_xticks(range(len(piv_p.index)))
    ax.set_xticklabels(piv_p.index, rotation=45, ha="right", fontsize=8)
    ax.set_ylabel("MAE (µm)")
    ax.set_title("M08B2 LOSO: Condition-Level MAE Profile (Clean + P01-P16)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7, ncol=2)
    manifest.append(save_fig(fig, "fig06_corruption_profile_p01_p16"))

    # 7. Extra-Trees Enhancement Contrasts
    fig, ax = plt.subplots(figsize=(8.5, 5))
    x_et = np.arange(len(et))
    ax.bar(x_et - 0.18, et["pooled_delta_clean_vs_e01"], width=0.36, label="Delta Clean MAE vs E01 (µm)")
    ax.bar(x_et + 0.18, et["pooled_delta_corr_vs_e01"], width=0.36, label="Delta Corrupted MAE vs E01 (µm)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xticks(x_et)
    ax.set_xticklabels(et["pipeline_id"])
    ax.set_ylabel("MAE Difference vs E01 (µm)")
    ax.set_title("M08B2 LOSO: Extra-Trees Enhancement Contrasts vs E01/B01")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    manifest.append(save_fig(fig, "fig07_et_enhancement_contrasts"))

    # 8. Worst-Condition & Worst-Series MAE
    fig, ax = plt.subplots(figsize=(10, 5.5))
    x_sb = np.arange(len(sb))
    ax.bar(x_sb - 0.25, sb["sb_worst_condition_mae_um"], width=0.25, label="SB Worst-Condition MAE")
    ax.bar(x_sb, sb["worst_series_clean_mae_um"], width=0.25, label="Worst-Series Clean MAE")
    ax.bar(x_sb + 0.25, sb["worst_series_corrupted_mae_um"], width=0.25, label="Worst-Series Corrupted MAE")
    ax.set_xticks(x_sb)
    ax.set_xticklabels(sb["role_id"], rotation=20, ha="right")
    ax.set_ylabel("MAE (µm)")
    ax.set_title("M08B2 LOSO: Tail Risk (Worst-Condition & Worst-Series MAE)")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    manifest.append(save_fig(fig, "fig08_worst_condition_and_worst_series"))

    # 9. Compute vs Accuracy Tradeoff
    acct["pipeline_id"] = acct["slot_id"].str.rsplit("__L", n=1).str[0]
    dur = acct.groupby("pipeline_id", as_index=False)["complete_elapsed_sec"].sum().rename(columns={"complete_elapsed_sec": "elapsed_sec"})
    comp = obs.merge(dur, on="pipeline_id")
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    ax.scatter(comp["elapsed_sec"], comp["raw_clean_mae_um"], s=90, label="Clean MAE (µm)", color="#2563eb")
    ax.scatter(comp["elapsed_sec"], comp["raw_mean_corrupted_mae_um"], s=90, marker="^", label="Mean Corrupted MAE (µm)", color="#dc2626")
    for _, r in comp.iterrows():
        ax.annotate(r["role_id"], (r["elapsed_sec"], r["raw_clean_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=8)
    ax.set_xlabel("Total 4-Fold Execution Time (s)")
    ax.set_ylabel("Observation-Pooled MAE (µm)")
    ax.set_title("M08B2 LOSO: Compute Cost vs Generalization & Robustness")
    ax.legend()
    ax.grid(True, alpha=0.3)
    manifest.append(save_fig(fig, "fig09_compute_vs_accuracy_tradeoff"))

    # 10. Clean Calibration Slope & CCC
    clean_cond = raw_cond[raw_cond["condition_id"] == "CLEAN"].merge(obs[["pipeline_id", "role_id"]], on="pipeline_id").set_index("pipeline_id").loc[obs["pipeline_id"]].reset_index()
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))
    axes[0].bar(clean_cond["role_id"], clean_cond["cal_slope"], color="#0d9488")
    axes[0].axhline(1.0, color="black", linestyle="--", linewidth=0.8)
    axes[0].set_title("Clean Calibration Slope (LOSO)")
    axes[0].set_ylabel("Slope")
    axes[0].tick_params(axis="x", rotation=25)
    axes[0].grid(True, axis="y", alpha=0.3)

    axes[1].bar(clean_cond["role_id"], clean_cond["ccc"], color="#4f46e5")
    axes[1].set_title("Clean Concordance Correlation Coefficient (CCC)")
    axes[1].set_ylabel("CCC")
    axes[1].set_ylim(0.9, 1.0)
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].grid(True, axis="y", alpha=0.3)
    manifest.append(save_fig(fig, "fig10_calibration_slope_and_ccc"))

    # 11. Analytical Tolerance Curves (Clean)
    tol_clean = tol_df[(tol_df["prediction_policy"] == "RAW") & (tol_df["condition_id"] == "CLEAN")].merge(obs[["pipeline_id", "role_id"]], on="pipeline_id").set_index("pipeline_id").loc[obs["pipeline_id"]].reset_index()
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    x_t = np.arange(len(tol_clean))
    for col, lbl in [("tol_5um", "<= 5 µm"), ("tol_10um", "<= 10 µm"), ("tol_20um", "<= 20 µm"), ("tol_50um", "<= 50 µm")]:
        ax.plot(x_t, tol_clean[col] * 100.0, marker="o", label=lbl)
    ax.set_xticks(x_t)
    ax.set_xticklabels(tol_clean["role_id"], rotation=20, ha="right")
    ax.set_ylabel("Predictions Within Tolerance (%)")
    ax.set_title("M08B2 LOSO: Clean Analytical Tolerance Acceptance (%)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    manifest.append(save_fig(fig, "fig11_analytical_tolerance_curves"))

    # 12. Observation-Pooled vs Series-Balanced Shift
    shift = obs.merge(sb, on=["pipeline_id", "role_id"], suffixes=("_obs", "_sb"))
    fig, ax = plt.subplots(figsize=(9.5, 5))
    x_s = np.arange(len(shift))
    ax.bar(x_s - 0.18, shift["raw_clean_mae_um_sb"] - shift["raw_clean_mae_um_obs"], width=0.36, label="SB - Obs Clean MAE (µm)")
    ax.bar(x_s + 0.18, shift["raw_mean_corrupted_mae_um_sb"] - shift["raw_mean_corrupted_mae_um_obs"], width=0.36, label="SB - Obs Corrupted MAE (µm)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xticks(x_s)
    ax.set_xticklabels(shift["role_id"], rotation=20, ha="right")
    ax.set_ylabel("Series-Balanced minus Observation-Pooled (µm)")
    ax.set_title("M08B2 LOSO: Impact of Series-Balanced Weighting on MAE")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    manifest.append(save_fig(fig, "fig12_series_balance_shift"))

    return manifest


def create_and_execute_notebook() -> dict[str, Any]:
    nb = new_notebook()
    cells = [
        new_markdown_cell("# Notebook 17 — M08B2 Leave-One-Series-Out (Protocol C) Generalization & Robustness Analysis\n\n"
                          "Evaluates 8 frozen pipelines across 4 held-out series folds (`CMd_0.23_20mths`, `CMd_0.23_2mths`, `CMd_0.28_20mths`, `CMd_0.28_2mths`) under Protocol C (32 slots, 2,597,328 verified predictions)."),
        new_code_cell("import json\nfrom pathlib import Path\nimport pandas as pd\nfrom IPython.display import display, Image\n\n"
                      "RUN_DIR = Path('../reports/runs/M08B2_20261204_020217_DESKTOP-CQB09OU')\n"
                      "SCI_DIR = RUN_DIR / 'scientific_analysis'\n"
                      "MATCH_DIR = RUN_DIR / 'matched_protocol_analysis'\n"
                      "LEDGER_DIR = RUN_DIR / 'persistent_ledger'\n"
                      "FIG_DIR = RUN_DIR / 'figures'\n"
                      "print('Run directory:', RUN_DIR.resolve())"),
        new_markdown_cell("## 1. Scientific Budget Reconciliation & Operation Counts"),
        new_code_cell("budget = json.loads((LEDGER_DIR / 'M08B2_SCIENTIFIC_BUDGET_RECONCILIATION.json').read_text())\n"
                      "print(json.dumps(budget, indent=2))\n"
                      "op_counts = pd.read_csv(LEDGER_DIR / 'M08B2_ACTUAL_OPERATION_COUNTS.csv')\n"
                      "display(op_counts.groupby('pipeline_id')[['fit_started','fit_returned','fm03_primary_ctx_started','fm03_total_ctx_completed','eval_conditions','new_predictions']].sum())"),
        new_markdown_cell("## 2. Observation-Pooled & Series-Balanced LOSO Metrics + Pareto Frontier C"),
        new_code_cell("obs_pareto = pd.read_csv(SCI_DIR / 'M08B2_PARETO_FRONTIER_C.csv')\n"
                      "sb_pareto = pd.read_csv(SCI_DIR / 'M08B2_SERIES_BALANCED_PARETO_FRONTIER_C.csv')\n"
                      "print('Observation-Pooled Pareto C:')\n"
                      "display(obs_pareto)\n"
                      "print('Series-Balanced Pareto C:')\n"
                      "display(sb_pareto)"),
        new_markdown_cell("## 3. Per-Series Held-Out Generalization & Matched 3-Fold / 5-Fold Comparisons"),
        new_code_cell("series_df = pd.read_csv(SCI_DIR / 'M08B2_SERIES_LEVEL_METRICS.csv')\n"
                      "display(series_df.pivot(index='pipeline_id', columns='heldout_series', values='clean_mae_um'))\n"
                      "m3 = pd.read_csv(MATCH_DIR / 'M08B2_MATCHED_THREE_FOLD_COMPARISON.csv')\n"
                      "m5 = pd.read_csv(MATCH_DIR / 'M08B2_MATCHED_FIVE_FOLD_COMPARISON.csv')\n"
                      "display(m3)\n"
                      "display(m5)"),
        new_markdown_cell("## 4. Extra-Trees Enhancement Contrasts & Analytical Tolerance"),
        new_code_cell("et = pd.read_csv(MATCH_DIR / 'M08B2_EXTRA_TREES_ENHANCEMENT_CONTRASTS.csv')\n"
                      "tol = pd.read_csv(SCI_DIR / 'M08B2_ANALYTICAL_TOLERANCE_METRICS.csv')\n"
                      "display(et)\n"
                      "display(tol[(tol['prediction_policy'] == 'RAW') & (tol['condition_id'] == 'CLEAN')])"),
        new_markdown_cell("## 5. Key Visualizations"),
        new_code_cell("for name in ['fig01_obs_pooled_pareto_c.png', 'fig02_series_balanced_pareto_c.png', 'fig03_per_series_clean_mae_heatmap.png', 'fig05_matched_protocol_generalization_gap.png', 'fig06_corruption_profile_p01_p16.png']:\n"
                      "    display(Image(filename=str(FIG_DIR / name)))"),
    ]
    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, NB_PATH)

    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", str(NB_PATH)], check=True)
    subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", str(NB_PATH)], check=True)
    return {"ipynb": str(NB_PATH), "html": str(NB_HTML), "ipynb_exists": NB_PATH.exists(), "html_exists": NB_HTML.exists()}


def write_future_plans() -> None:
    PLAN_DIR.mkdir(parents=True, exist_ok=True)
    (PLAN_DIR / "M08B2_PROPOSED_REFERENCE_TRACK_PLAN.md").write_text(
        "# M08B2 Proposed Reference Track Plan (RF03 / RF04 / RF05)\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
        "## Scope\n"
        "- Target reference configurations: `RF03`, `RF04`, `RF05` (with explicit non-negotiable leakage guard against `RF01`/`RF02` or held-out series exposure).\n"
        "- Protocols to cover when authorized: Protocol B (`Runs 23/25/27` 3-fold), Protocol B-5 (`Run 28` 5-fold), and Protocol C (`Run 30` 4-fold LOSO).\n"
        "- Acceptance gates: same G01–G16 and strict `0` retry policy; must not be executed until explicitly authorized by researcher.\n",
        encoding="utf-8",
    )
    (PLAN_DIR / "M08B2_PROPOSED_STATISTICAL_ANALYSIS_PLAN.md").write_text(
        "# M08B2 Proposed Cluster-Aware Statistical Analysis Plan (M08C)\n\n"
        "**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
        "## Planned Analyses\n"
        "1. **Measurement Agreement:** Bland-Altman (mean bias & 95% LoA), Lin's CCC, Passing-Bablok / Deming calibration across Protocol B (3-fold), 5-fold, and Protocol C (LOSO) verified predictions.\n"
        "2. **Cluster-Aware Inference:** Specimen-cluster and series-cluster block bootstrap (accounting for repeated measurements per specimen and 4-series hierarchy) for pairwise `Delta MAE` and `Delta Corrupted MAE` across Pareto C members (`ML01__RP00__AU00`, `DL03__RP05__AU03`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, `FM03__RP00__AU00`, `ML01__RP05__AU02/AU04`).\n"
        "3. **Multiplicity Control:** Holm-Bonferroni / Benjamini-Hochberg adjustment over pre-registered primary contrasts.\n",
        encoding="utf-8",
    )


def verify_env_and_protected() -> tuple[dict[str, Any], dict[str, Any]]:
    before = json.loads((RUN_DIR / "resource_evidence" / "M08B2_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))
    after_envs = []
    unchanged_count = 0
    for env in before["environments"]:
        snap = capture_env_snapshot(env["venv"])
        matched = (snap["pip_freeze_sha256"] == env["pip_freeze_sha256"]) and (snap["pyvenv_cfg_sha256"] == env["pyvenv_cfg_sha256"])
        if matched:
            unchanged_count += 1
        snap["matched_before"] = matched
        after_envs.append(snap)
    after_obj = {"run_id": before["run_id"], "total_envs": len(after_envs), "unchanged_count": unchanged_count, "all_unchanged": unchanged_count == len(after_envs), "environments": after_envs}
    (RUN_DIR / "resource_evidence" / "M08B2_AFTER_ENV_INTEGRITY.json").write_text(json.dumps(after_obj, indent=2), encoding="utf-8")

    prot_df = pd.read_csv(RUN_DIR / "historical_closure" / "M08B2_PROTECTED_FILE_REGISTER.csv")
    prot_rows = []
    for _, r in prot_df.iterrows():
        p = Path(r["path"])
        exists = p.exists()
        cur_sha = sha256_file(p) if exists else None
        prot_rows.append({"path": r["path"], "exists": exists, "expected_sha256": r["sha256"], "actual_sha256": cur_sha, "matched": cur_sha == r["sha256"]})
    prot_obj = {"total_protected": len(prot_rows), "matched_count": sum(1 for x in prot_rows if x["matched"]), "all_matched": all(x["matched"] for x in prot_rows), "files": prot_rows}
    (RUN_DIR / "historical_closure" / "M08B2_PROTECTED_FILE_VERIFICATION.json").write_text(json.dumps(prot_obj, indent=2), encoding="utf-8")
    return after_obj, prot_obj


def make_zip(zip_path: Path, files: list[tuple[Path, str]]) -> dict[str, Any]:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in files:
            if src.exists() and src.is_file():
                zf.write(src, arcname=arc)
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        n_entries = len(zf.namelist())
    return {"zip": zip_path.name, "entries": n_entries, "bad_entry": bad, "ok": bad is None, "sha256": sha256_file(zip_path), "size_bytes": zip_path.stat().st_size}


def package_archives() -> dict[str, Any]:
    FOR_REVIEW.mkdir(parents=True, exist_ok=True)
    zips_info: list[dict[str, Any]] = []

    # 1. Review package
    rev_files: list[tuple[Path, str]] = []
    for sub in ["scientific_analysis", "matched_protocol_analysis", "future_planning", "figures", "historical_closure", "resource_evidence", "feasibility"]:
        for p in sorted((RUN_DIR / sub).rglob("*")):
            if p.is_file():
                rev_files.append((p, str(p.relative_to(RUN_DIR))))
    for extra in [NB_PATH, NB_HTML, ROOT / "docs" / "DECISIONS.md"]:
        if extra.exists():
            rev_files.append((extra, f"repo/{extra.relative_to(ROOT)}"))
    zips_info.append(make_zip(FOR_REVIEW / "M08B2_review_package.zip", rev_files))

    # 2. Execution evidence (including actual .py files)
    exec_files: list[tuple[Path, str]] = []
    for sub in ["persistent_ledger", "attempts", "source_snapshots"]:
        for p in sorted((RUN_DIR / sub).rglob("*")):
            if p.is_file() and not p.name.endswith(".csv.gz"):
                exec_files.append((p, str(p.relative_to(RUN_DIR))))
    for py_p in list((ROOT / "scripts").glob("*m08b2*.py")) + list((ROOT / "src").rglob("*m08b2*.py")) + list((ROOT / "tests").glob("*m08b2*.py")):
        if py_p.is_file():
            exec_files.append((py_p, f"code/{py_p.relative_to(ROOT)}"))
    zips_info.append(make_zip(FOR_REVIEW / "M08B2_execution_evidence.zip", exec_files))

    # 3. Synthetic readiness evidence
    sr_files: list[tuple[Path, str]] = []
    for p in sorted((RUN_DIR / "synthetic_readiness").rglob("*")):
        if p.is_file() and not p.name.endswith(".npz"):
            sr_files.append((p, str(p.relative_to(RUN_DIR))))
    zips_info.append(make_zip(FOR_REVIEW / "M08B2_synthetic_readiness_evidence.zip", sr_files))

    # 4. Data identity evidence
    di_files = [(p, str(p.relative_to(RUN_DIR))) for p in sorted((RUN_DIR / "split_identity").rglob("*")) if p.is_file() and not p.name.endswith(".npz")]
    zips_info.append(make_zip(FOR_REVIEW / "M08B2_data_identity_evidence.zip", di_files))

    # 5. Numerical probe evidence
    np_files: list[tuple[Path, str]] = []
    for p in sorted((RUN_DIR / "numerical_probes").rglob("*")):
        if p.is_file():
            np_files.append((p, str(p.relative_to(RUN_DIR))))
    for p in sorted((RUN_DIR / "attempts").rglob("probe_*")):
        if p.is_file():
            np_files.append((p, str(p.relative_to(RUN_DIR))))
    for extra in ["M08B2_NUMERICAL_DISCREPANCY_METRICS.csv", "M08B2_NUMERICAL_PROBE_REGISTER.csv", "M08B2_G08_READINESS_REGISTER.csv"]:
        ep = LEDGER_DIR / extra
        if ep.exists():
            np_files.append((ep, str(ep.relative_to(RUN_DIR))))
    zips_info.append(make_zip(FOR_REVIEW / "M08B2_numerical_probe_evidence.zip", np_files))

    # 6. Prediction evidence per model family + index
    pred_index_rows = []
    families = {"ML01": "ML01__", "DL03": "DL03__", "HY03": "HY03_SINGLE_RAW__", "FM03": "FM03__", "SG06": "SG06__"}
    for fam, prefix in families.items():
        fam_files = []
        for p in sorted((RUN_DIR / "predictions").rglob("*")):
            if p.is_file() and any(part.startswith(prefix) for part in p.parts):
                fam_files.append((p, str(p.relative_to(RUN_DIR))))
                pred_index_rows.append({"family": fam, "file": str(p.relative_to(RUN_DIR)), "size_bytes": p.stat().st_size, "sha256": sha256_file(p)})
        zips_info.append(make_zip(FOR_REVIEW / f"M08B2_prediction_evidence_{fam}.zip", fam_files))

    pd.DataFrame(pred_index_rows).to_csv(FOR_REVIEW / "M08B2_PREDICTION_ARCHIVE_INDEX.csv", index=False)

    integ = {"run_id": "M08B2_20261204_020217_DESKTOP-CQB09OU", "all_ok": all(z["ok"] for z in zips_info), "archives": zips_info}
    (FOR_REVIEW / "M08B2_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps(integ, indent=2), encoding="utf-8")

    sha_lines = [f"{z['sha256']}  {z['zip']}" for z in zips_info]
    sha_lines.append(f"{sha256_file(FOR_REVIEW / 'M08B2_PREDICTION_ARCHIVE_INDEX.csv')}  M08B2_PREDICTION_ARCHIVE_INDEX.csv")
    sha_lines.append(f"{sha256_file(FOR_REVIEW / 'M08B2_ARCHIVE_INTEGRITY_VERIFICATION.json')}  M08B2_ARCHIVE_INTEGRITY_VERIFICATION.json")
    (FOR_REVIEW / "M08B2_SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    return integ


def main() -> None:
    figs = generate_figures()
    nb_info = create_and_execute_notebook()
    write_future_plans()
    after_env, prot = verify_env_and_protected()
    integ = package_archives()
    summary = {
        "figures_count": len(figs),
        "notebook": nb_info,
        "after_env_all_unchanged": after_env["all_unchanged"],
        "protected_all_matched": prot["all_matched"],
        "archives_all_ok": integ["all_ok"],
        "archives_count": len(integ["archives"]),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
