"""Run 28 (M08B1) 25 Scientific Figures (PNG + SVG + data) and Substantive Notebook 15 Execution."""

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


def _save(fig, stem: Path) -> None:
    stem.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(stem.with_suffix(".png"), dpi=220, bbox_inches="tight")
    fig.savefig(stem.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").read_text(encoding="utf-8").strip())
    fig_dir = run_dir / "figures"
    sa_dir = run_dir / "scientific_analysis"
    se_dir = run_dir / "sensitivity_analysis"
    pl_dir = run_dir / "persistent_ledger"

    raw_df = pd.read_csv(sa_dir / "M08B1_COMPLETE_RAW_METRICS.csv")
    cond_df = pd.read_csv(sa_dir / "M08B1_CONDITION_LEVEL_METRICS.csv")
    fold_df = pd.read_csv(sa_dir / "M08B1_FOLD_LEVEL_METRICS.csv")
    zw_df = pd.read_csv(sa_dir / "M08B1_ZERO_POSITIVE_WIDTH_METRICS.csv")
    tol_df = pd.read_csv(sa_dir / "M08B1_ANALYTICAL_TOLERANCE_METRICS.csv")
    sg_df = pd.read_csv(sa_dir / "M08B1_SUBGROUP_METRICS.csv")
    sens_df = pd.read_csv(se_dir / "M08B1_MATCHED_PROTOCOL_COMPARISON.csv")
    et_df = pd.read_csv(se_dir / "M08B1_MATCHED_EXTRA_TREES_ENHANCEMENT_COMPARISON.csv")
    pa5 = pd.read_csv(se_dir / "M08B1_PARETO_FRONTIER_A5.csv")
    pb5 = pd.read_csv(se_dir / "M08B1_PARETO_FRONTIER_B5.csv")
    pc5 = pd.read_csv(se_dir / "M08B1_PARETO_FRONTIER_C5.csv")
    pc3 = pd.read_csv(se_dir / "M08B1_MATCHED_HISTORICAL_PARETO_FRONTIERS.csv")
    cov_5f = pd.read_csv(run_dir / "split_verification" / "M08B1_FOLD_SERIES_COVERAGE.csv")
    mem_5f = pd.read_csv(run_dir / "split_verification" / "M08B1_FIVE_FOLD_MEMBERSHIP_REGISTER.csv")
    aug_df = pd.read_csv(run_dir / "augmentation" / "M08B1_AUGMENTATION_MATRIX_REGISTER.csv")
    disc_df = pd.read_csv(pl_dir / "M08B1_NUMERICAL_DISCREPANCY_METRICS.csv")
    res_df = pd.read_csv(run_dir / "resource_evidence" / "M08B1_RESOURCE_USAGE.csv")

    # 1. Three-fold vs five-fold split design
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.bar(mem_5f["fold_id"].astype(str), mem_5f["held_out_rows"], label="Held-out", color="#2b8cbe")
    ax.bar(mem_5f["fold_id"].astype(str), mem_5f["fitting_rows"], bottom=mem_5f["held_out_rows"], label="Fitting", color="#a6bddb")
    ax.set_title("Fig 1: Five-Fold Grouped Split Design (19,098 obs/fold total)")
    ax.set_xlabel("Fold")
    ax.set_ylabel("Rows")
    ax.legend()
    _save(fig, fig_dir / "fig01_split_design")

    # 2. Five-fold Series coverage
    piv_ser = cov_5f.pivot(index="fold_id", columns="Series", values="n_held_out_rows").fillna(0)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    piv_ser.plot(kind="bar", stacked=True, ax=ax)
    ax.set_title("Fig 2: Five-Fold Held-Out Series Coverage")
    ax.set_ylabel("Held-Out Rows")
    _save(fig, fig_dir / "fig02_series_coverage")

    # 3. Eval repartition identity (85 matrices)
    rep_df = pd.read_csv(run_dir / "evaluation_repartition" / "M08B1_EVALUATION_REPARTITION_REGISTER.csv")
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.bar(["Historical 3-Fold (51)", "Repartitioned 5-Fold (85)"], [51, len(rep_df)], color=["#7570b3", "#1b9e77"])
    ax.set_title("Fig 3: Canonical Evaluation Matrices (100% Exact Row Equality)")
    ax.set_ylabel("Matrix Count")
    _save(fig, fig_dir / "fig03_eval_repartition")

    # 4. Augmentation scope
    fig, ax = plt.subplots(figsize=(7, 3.8))
    aug_df.groupby("policy_code")["n_rows"].sum().plot(kind="bar", ax=ax, color="#d95f02")
    ax.set_title("Fig 4: Fresh Training-Only Augmentation Scope (Namespace 80028)")
    ax.set_ylabel("Expanded Fitting Rows")
    _save(fig, fig_dir / "fig04_augmentation_scope")

    # 5. Numerical readiness
    fig, ax = plt.subplots(figsize=(8, 4.0))
    disc_df.groupby("model_id")["max_abs_diff_um"].max().plot(kind="bar", ax=ax, logy=True, color="#2b8cbe")
    ax.set_title("Fig 5: Max Synthetic Probe Discrepancy by Model (log10 um)")
    ax.set_ylabel("Max Abs Diff (um)")
    _save(fig, fig_dir / "fig05_numerical_readiness")

    # 6. Scientific coverage
    att_df = pd.read_csv(pl_dir / "M08B1_ATTEMPT_REGISTER.csv")
    fig, ax = plt.subplots(figsize=(7, 3.5))
    att_df["state"].value_counts().plot(kind="bar", ax=ax, color="#1b9e77")
    ax.set_title("Fig 6: M08B1 60-Slot Acceptance State Distribution")
    ax.set_ylabel("Slots")
    _save(fig, fig_dir / "fig06_scientific_coverage")

    # 7. Clean MAE leaderboard
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    s7 = raw_df.sort_values("raw_clean_mae_um")
    ax.barh(s7["pipeline_id"], s7["raw_clean_mae_um"], color="#1b9e77")
    ax.invert_yaxis()
    ax.set_xlabel("RAW CLEAN MAE (um)")
    ax.set_title("Fig 7: Five-Fold Clean RAW MAE Leaderboard")
    _save(fig, fig_dir / "fig07_clean_mae_leaderboard")

    # 8. Mean Corrupted MAE leaderboard
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    s8 = raw_df.sort_values("raw_mean_corrupted_mae_um")
    ax.barh(s8["pipeline_id"], s8["raw_mean_corrupted_mae_um"], color="#7570b3")
    ax.invert_yaxis()
    ax.set_xlabel("RAW Mean Corrupted MAE (um)")
    ax.set_title("Fig 8: Five-Fold Mean Corrupted RAW MAE Leaderboard")
    _save(fig, fig_dir / "fig08_corrupted_mae_leaderboard")

    # 9. Worst-condition MAE
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    s9 = raw_df.sort_values("raw_worst_condition_mae_um")
    ax.barh(s9["pipeline_id"], s9["raw_worst_condition_mae_um"], color="#d95f02")
    ax.invert_yaxis()
    ax.set_xlabel("RAW Worst-Condition MAE (um)")
    ax.set_title("Fig 9: Five-Fold Worst-Condition RAW MAE")
    _save(fig, fig_dir / "fig09_worst_condition_mae")

    # 10. Condition heatmap
    rc = cond_df.loc[cond_df["prediction_policy"] == "RAW"].pivot(index="pipeline_id", columns="condition_id", values="mae_um")
    cols = ["CLEAN"] + sorted([c for c in rc.columns if c != "CLEAN"])
    rc = rc[cols].loc[s8["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(11, 5.5))
    im = ax.imshow(np.log10(np.maximum(rc.to_numpy(dtype=float), 1e-3)), aspect="auto", cmap="viridis")
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=45, ha="right", fontsize=8)
    ax.set_yticks(range(len(rc.index)))
    ax.set_yticklabels(rc.index, fontsize=8)
    ax.set_title("Fig 10: 17-Condition RAW MAE Heatmap (log10 um)")
    fig.colorbar(im, ax=ax)
    _save(fig, fig_dir / "fig10_condition_heatmap")

    # 11. Per-fold error variation
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for pid, grp in fold_df.groupby("pipeline_id"):
        ax.plot(grp["fold_id"], grp["raw_clean_mae_um"], marker="o", label=pid, linewidth=1.2)
    ax.set_title("Fig 11: Five-Fold Per-Fold CLEAN RAW MAE Variation")
    ax.set_xlabel("Fold")
    ax.set_ylabel("CLEAN MAE (um)")
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=7)
    _save(fig, fig_dir / "fig11_fold_variation")

    # 12. Zero-width vs Positive-width CLEAN
    zw_c = zw_df.loc[(zw_df["condition_id"] == "CLEAN") & (zw_df["prediction_policy"] == "RAW")].set_index("pipeline_id").loc[s7["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    y = np.arange(len(zw_c))
    ax.barh(y - 0.18, zw_c["zw_mae_um"], height=0.35, label="Zero-Width MAE", color="#2b8cbe")
    ax.barh(y + 0.18, zw_c["pw_mae_um"], height=0.35, label="Positive-Width MAE", color="#e6ab02")
    ax.set_yticks(y)
    ax.set_yticklabels(zw_c.index, fontsize=8)
    ax.invert_yaxis()
    ax.legend()
    ax.set_title("Fig 12: Zero-Width vs Positive-Width CLEAN RAW MAE")
    _save(fig, fig_dir / "fig12_zw_vs_pw")

    # 13. Analytical tolerance accuracy
    tol_c = tol_df.loc[(tol_df["condition_id"] == "CLEAN") & (tol_df["prediction_policy"] == "RAW")].set_index("pipeline_id").loc[s7["pipeline_id"]]
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    tol_c[["tol_5um", "tol_10um", "tol_20um", "tol_50um"]].plot(kind="barh", ax=ax)
    ax.invert_yaxis()
    ax.set_title("Fig 13: CLEAN Analytical Tolerance Retention (±5/10/20/50 um)")
    _save(fig, fig_dir / "fig13_analytical_tolerances")

    # 14. Series-specific sensitivity
    sg_ser = sg_df.loc[sg_df["subgroup_type"] == "Series"].pivot(index="pipeline_id", columns="subgroup_value", values="raw_mae_um")
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sg_ser.plot(kind="bar", ax=ax)
    ax.set_title("Fig 14: Series-Specific CLEAN RAW MAE")
    ax.set_ylabel("MAE (um)")
    _save(fig, fig_dir / "fig14_series_sensitivity")

    # 15. Stage-specific sensitivity
    sg_stg = sg_df.loc[sg_df["subgroup_type"] == "Stage"].pivot(index="pipeline_id", columns="subgroup_value", values="raw_mae_um")
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sg_stg.plot(kind="bar", ax=ax)
    ax.set_title("Fig 15: Stage-Specific CLEAN RAW MAE")
    ax.set_ylabel("MAE (um)")
    _save(fig, fig_dir / "fig15_stage_sensitivity")

    # 16-18. Matched 3-fold vs 5-fold Clean, Mean Corrupted, and Deltas
    for idx, (col3, col5, dcol, title, fname) in enumerate([
        ("clean_3f_um", "clean_5f_um", "delta_clean_mae_um", "Fig 16: Matched 3-Fold vs 5-Fold CLEAN MAE", "fig16_matched_clean"),
        ("corrupted_3f_um", "corrupted_5f_um", "delta_corrupted_mae_um", "Fig 17: Matched 3-Fold vs 5-Fold Mean Corrupted MAE", "fig17_matched_corrupted"),
    ]):
        fig, ax = plt.subplots(figsize=(8.5, 4.8))
        y = np.arange(len(sens_df))
        ax.barh(y - 0.18, sens_df[col3], height=0.35, label="3-Fold", color="#7570b3")
        ax.barh(y + 0.18, sens_df[col5], height=0.35, label="5-Fold", color="#1b9e77")
        ax.set_yticks(y)
        ax.set_yticklabels(sens_df["pipeline_id"], fontsize=8)
        ax.invert_yaxis()
        ax.legend()
        ax.set_title(title)
        _save(fig, fig_dir / fname)

    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    y = np.arange(len(sens_df))
    ax.barh(y - 0.18, sens_df["delta_clean_mae_um"], height=0.35, label="Delta Clean (5F-3F)", color="#2b8cbe")
    ax.barh(y + 0.18, sens_df["delta_corrupted_mae_um"], height=0.35, label="Delta Corrupted (5F-3F)", color="#d95f02")
    ax.axvline(0.0, color="black", linewidth=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels(sens_df["pipeline_id"], fontsize=8)
    ax.invert_yaxis()
    ax.legend()
    ax.set_title("Fig 18: Matched Protocol Error Changes (5-Fold minus 3-Fold, um)")
    _save(fig, fig_dir / "fig18_matched_deltas")

    # 19. Matched Extra Trees enhancement trade-offs
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(et_df["delta_clean_vs_e01_3f"], et_df["delta_corr_vs_e01_3f"], label="3-Fold vs E01", marker="o", s=70)
    ax.scatter(et_df["delta_clean_vs_e01_5f"], et_df["delta_corr_vs_e01_5f"], label="5-Fold vs E01", marker="^", s=70)
    for _, r in et_df.iterrows():
        ax.annotate(r["role_id"], (r["delta_clean_vs_e01_5f"], r["delta_corr_vs_e01_5f"]), fontsize=8)
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.axvline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.set_xlabel("Delta Clean MAE vs E01 (um)")
    ax.set_ylabel("Delta Corrupted MAE vs E01 (um)")
    ax.set_title("Fig 19: Matched Extra Trees Enhancement Trade-offs (3-Fold vs 5-Fold)")
    ax.legend()
    _save(fig, fig_dir / "fig19_et_enhancements")

    # 20-22. Pareto A5, B5, C5
    for df_p, title, fname in [
        (pa5, "Fig 20: Five-Fold Pareto Frontier A5 (Track I Subset)", "fig20_pareto_a5"),
        (pb5, "Fig 21: Five-Fold Pareto Frontier B5 (Track II Subset)", "fig21_pareto_b5"),
        (pc5, "Fig 22: Five-Fold Integrated Pareto Frontier C5", "fig22_pareto_c5"),
    ]:
        fig, ax = plt.subplots(figsize=(7.5, 5.0))
        dom = df_p.loc[~df_p["is_pareto_efficient"]]
        eff = df_p.loc[df_p["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
        ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], c="#888888", label="Dominated")
        ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], c="#d95f02", s=75, label="Pareto Efficient")
        ax.plot(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], "--", color="#d95f02")
        for _, r in df_p.iterrows():
            ax.annotate(r["role_id"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), fontsize=8, xytext=(4, 4), textcoords="offset points")
        ax.set_xlabel("RAW CLEAN MAE (um)")
        ax.set_ylabel("RAW Mean Corrupted MAE (um)")
        ax.set_title(title)
        ax.legend()
        _save(fig, fig_dir / fname)

    # 23. Matched Pareto movement
    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    e3 = pc3.loc[pc3["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
    e5 = pc5.loc[pc5["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
    ax.plot(e3["raw_clean_mae_um"], e3["raw_mean_corrupted_mae_um"], "o--", label="Matched 3-Fold Frontier", color="#7570b3")
    ax.plot(e5["raw_clean_mae_um"], e5["raw_mean_corrupted_mae_um"], "s-", label="5-Fold Frontier C5", color="#1b9e77")
    ax.set_xlabel("RAW CLEAN MAE (um)")
    ax.set_ylabel("RAW Mean Corrupted MAE (um)")
    ax.set_title("Fig 23: Matched 3-Fold vs 5-Fold Pareto Frontier Movement")
    ax.legend()
    _save(fig, fig_dir / "fig23_pareto_movement")

    # 24. Resource usage & cumulative budget
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    res_df.groupby("pipeline_id")["complete_elapsed_sec"].sum().sort_values().plot(kind="barh", ax=ax, color="#2b8cbe")
    ax.set_xlabel("Total Elapsed Seconds (5 folds)")
    ax.set_title("Fig 24: Actual Complete-Attempt Elapsed Time by Pipeline")
    _save(fig, fig_dir / "fig24_resource_usage")

    # 25. Proposed LOSO candidate coverage
    loso_df = pd.read_csv(REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv")
    fig, ax = plt.subplots(figsize=(7.5, 4.0))
    loso_df["Series"].value_counts().plot(kind="bar", ax=ax, color="#e6ab02")
    ax.set_title("Fig 25: Proposed LOSO Held-Out Series Sizes (Not Executed)")
    ax.set_ylabel("Observations")
    _save(fig, fig_dir / "fig25_proposed_loso")

    # Build & execute substantive Notebook 15 using kernel krkcmd-research-newpc
    nb_path = REPO_ROOT / "notebooks" / "15_M08B1_five_fold_grouped_sensitivity_analysis.ipynb"
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# Notebook 15 — M08B1 Five-Fold Grouped Sensitivity Analysis\n\nSubstantive independent recomputation from saved Run 28 predictions and matched 3-fold historical evidence."),
        nbf.v4.new_code_cell(
            f"from pathlib import Path\nimport json, numpy as np, pandas as pd\n"
            f"run_dir = Path(r'{run_dir}')\n"
            f"cov = json.loads((run_dir / 'independent_verification' / 'M08B1_SCIENTIFIC_COVERAGE.json').read_text())\n"
            f"print('Scientific coverage:', cov)\n"
            f"raw_df = pd.read_csv(run_dir / 'scientific_analysis' / 'M08B1_COMPLETE_RAW_METRICS.csv')\n"
            f"display(raw_df)"
        ),
        nbf.v4.new_code_cell(
            "# Independent saved-prediction recomputation on CLEAN & worst condition for top 2 + recovered baselines\n"
            "recomp = []\n"
            "for pid in raw_df['pipeline_id'].tolist():\n"
            "    files = sorted((run_dir / 'predictions').glob(f'{pid}__F*__scored_predictions.csv.gz'))\n"
            "    df = pd.concat([pd.read_csv(f, float_precision='round_trip') for f in files], ignore_index=True)\n"
            "    c = df.loc[df['condition_id'] == 'CLEAN']\n"
            "    mae_c = float(np.mean(np.abs(c['y_pred_raw_um'] - c['y_true_um'])))\n"
            "    corr = df.loc[df['condition_id'] != 'CLEAN'].groupby('condition_id').apply(lambda g: float(np.mean(np.abs(g['y_pred_raw_um'] - g['y_true_um']))), include_groups=False)\n"
            "    recomp.append({'pipeline_id': pid, 'n_rows': len(df), 'recomp_clean_mae': mae_c, 'recomp_mean_corr_mae': float(corr.mean())})\n"
            "recomp_df = pd.DataFrame(recomp)\n"
            "merged = raw_df.merge(recomp_df, on='pipeline_id')\n"
            "print('Max clean diff:', np.max(np.abs(merged['raw_clean_mae_um'] - merged['recomp_clean_mae'])))\n"
            "print('Max corr diff:', np.max(np.abs(merged['raw_mean_corrupted_mae_um'] - merged['recomp_mean_corr_mae'])))\n"
            "display(merged[['pipeline_id', 'role_id', 'raw_clean_mae_um', 'raw_mean_corrupted_mae_um', 'raw_worst_condition_mae_um']])"
        ),
        nbf.v4.new_code_cell(
            "sens = pd.read_csv(run_dir / 'sensitivity_analysis' / 'M08B1_MATCHED_PROTOCOL_COMPARISON.csv')\n"
            "display(sens)\n"
            "pc5 = pd.read_csv(run_dir / 'sensitivity_analysis' / 'M08B1_PARETO_FRONTIER_C5.csv')\n"
            "display(pc5.loc[pc5['is_pareto_efficient']])"
        ),
    ]
    nbf.write(nb, str(nb_path))

    py_exe = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", "--inplace", str(nb_path)], check=True)
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "html", "--output-dir", str(run_dir / "notebook"), str(nb_path)], check=True)
    print("Generated 25 PNG+SVG figures and executed Notebook 15")


if __name__ == "__main__":
    main()
