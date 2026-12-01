"""Generate M07B publication figures (PNG + SVG), fold-level effects, and analysis-only notebook."""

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
M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07A_DIR = ROOT / "reports" / "runs" / "M07A_20261201_092725_DESKTOP-CQB09OU"
METRICS_DIR = M07B_DIR / "metrics"
FIG_DIR = M07B_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
NB_PATH = ROOT / "notebooks" / "07_M07B_training_augmentation_analysis.ipynb"

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 9,
    "axes.titlesize": 11,
    "axes.labelsize": 9,
    "legend.fontsize": 8,
    "axes.grid": True,
    "grid.alpha": 0.25,
})


def populate_fold_level_effects() -> pd.DataFrame:
    """Compute fold-level clean and mean-corrupted MAE deltas vs AU00 baseline."""
    f_b = pd.read_csv(METRICS_DIR / "M07B_FOLD_CONDITION_METRICS_RAW.csv")
    f_a = pd.read_csv(M07A_DIR / "metrics" / "M07A_FOLD_CONDITION_METRICS_RAW.csv")
    f_a["variant_id_std"] = f_a["variant_id"] + "__AU00"

    def summarize(df: pd.DataFrame, id_col: str) -> pd.DataFrame:
        clean = df[df["condition_id"] == "CLEAN"][[id_col, "fold_id", "mae_um"]].rename(
            columns={"mae_um": "clean_mae_um"}
        )
        corr = (
            df[df["condition_id"] != "CLEAN"]
            .groupby([id_col, "fold_id"], as_index=False)["mae_um"]
            .mean()
            .rename(columns={"mae_um": "mean_corrupted_mae_um"})
        )
        return clean.merge(corr, on=[id_col, "fold_id"])

    sum_b = summarize(f_b, "variant_id")
    sum_a = summarize(f_a, "variant_id_std").rename(
        columns={
            "variant_id_std": "baseline_id",
            "clean_mae_um": "au00_clean_mae_um",
            "mean_corrupted_mae_um": "au00_corr_mae_um",
        }
    )

    meta = pd.read_csv(METRICS_DIR / "M07B_OOF_AGGREGATE_RAW.csv")[
        ["variant_id", "model_id", "representation_code", "augmentation_code", "source_phase"]
    ]
    new_b = sum_b.merge(meta[meta["source_phase"] == "NEW_M07B"], on="variant_id")
    new_b["baseline_id"] = new_b["model_id"] + "__" + new_b["representation_code"] + "__AU00"
    merged = new_b.merge(sum_a, on=["baseline_id", "fold_id"], how="left")
    merged["delta_clean_mae_um"] = merged["clean_mae_um"] - merged["au00_clean_mae_um"]
    merged["delta_corr_mae_um"] = merged["mean_corrupted_mae_um"] - merged["au00_corr_mae_um"]
    merged = merged.sort_values(["variant_id", "fold_id"]).reset_index(drop=True)
    merged.to_csv(METRICS_DIR / "M07B_FOLD_LEVEL_AUGMENTATION_EFFECTS.csv", index=False)
    return merged


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)


def generate_figures() -> list[str]:
    saved: list[str] = []
    agg = pd.read_csv(METRICS_DIR / "M07B_OOF_AGGREGATE_RAW.csv")
    fb = pd.read_csv(METRICS_DIR / "M07B_PARETO_BALANCED_DESIGN.csv")
    fc = pd.read_csv(METRICS_DIR / "M07B_PARETO_M07A_M07B_COMBINED.csv")
    fam = pd.read_csv(METRICS_DIR / "M07B_AUGMENTATION_EVALUATION_FAMILY_MATRIX.csv")
    zw = pd.read_csv(METRICS_DIR / "M07B_ZERO_WIDTH_ANALYSIS.csv")
    pw = pd.read_csv(METRICS_DIR / "M07B_POSITIVE_WIDTH_ANALYSIS.csv")
    cons = pd.read_csv(METRICS_DIR / "M07B_PREDICTION_CONSISTENCY.csv")
    eff = pd.read_csv(METRICS_DIR / "M07B_ACCURACY_ROBUSTNESS_EFFICIENCY.csv")

    # 1. Pareto Balanced Design (25 variants)
    fig, ax = plt.subplots(figsize=(8.2, 5.6))
    colors = {"ML01": "#1f77b4", "ML05": "#2ca02c", "DL03": "#d62728"}
    markers = {"AU00": "o", "AU01": "s", "AU02": "^", "AU03": "D", "AU04": "*"}
    for _, r in fb.iterrows():
        ax.scatter(
            r["clean_mae_um"],
            r["mean_corrupted_mae_um"],
            c=colors.get(r["model_id"], "#555555"),
            marker=markers.get(r["augmentation_code"], "o"),
            s=130 if r["augmentation_code"] == "AU04" else 65,
            edgecolors="black" if r["pareto_frontier_b"] else "none",
            linewidths=1.2 if r["pareto_frontier_b"] else 0.0,
            alpha=0.88,
        )
    front_b = fb[fb["pareto_frontier_b"]].sort_values("clean_mae_um")
    ax.plot(front_b["clean_mae_um"], front_b["mean_corrupted_mae_um"], "k--", lw=1.2, label="Frontier B")
    for _, r in front_b.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]),
                    xytext=(4, 4), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("M07B Frontier B — Balanced Design (25 Variants: 8 AU00 + 17 Augmented)")
    save_fig(fig, "fig01_m07b_pareto_balanced_design")
    saved.append("fig01_m07b_pareto_balanced_design")

    # 2. Combined M07A + M07B Pareto Frontier C (41 variants)
    fig, ax = plt.subplots(figsize=(8.5, 5.8))
    for phase, col, lbl in [
        ("INHERITED_M07A_AU00", "#1f77b4", "Inherited M07A (AU00, n=8)"),
        ("INHERITED_M07A_OTHER", "#9467bd", "Inherited M07A (Other RP, n=16)"),
        ("NEW_M07B", "#d62728", "New M07B Augmented (n=17)"),
    ]:
        sub = fc[fc["source_phase"] == phase]
        ax.scatter(sub["clean_mae_um"], sub["mean_corrupted_mae_um"], c=col, label=lbl, s=60, alpha=0.82)
    front_c = fc[fc["pareto_frontier_c"]].sort_values("clean_mae_um")
    ax.plot(front_c["clean_mae_um"], front_c["mean_corrupted_mae_um"], "k--", lw=1.3, label="Frontier C (Combined)")
    for _, r in front_c.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]),
                    xytext=(4, 4), textcoords="offset points", fontsize=7.2)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("M07B Frontier C — Combined M07A + M07B Landscape (41 Variants)")
    ax.legend(loc="upper right")
    save_fig(fig, "fig02_m07b_pareto_combined_m07a_m07b")
    saved.append("fig02_m07b_pareto_combined_m07a_m07b")

    # 3. Augmentation Policy Heatmap (Mean Corrupted MAE)
    agg["pipeline"] = agg["model_id"] + "__" + agg["representation_code"]
    piv = agg.pivot(index="pipeline", columns="augmentation_code", values="mean_corrupted_mae_um")
    piv = piv.reindex(columns=["AU00", "AU01", "AU02", "AU03", "AU04"])
    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    data = piv.to_numpy(dtype=float)
    im = ax.imshow(np.ma.masked_invalid(data), cmap="viridis_r", aspect="auto")
    ax.set_xticks(range(len(piv.columns)))
    ax.set_xticklabels(piv.columns)
    ax.set_yticks(range(len(piv.index)))
    ax.set_yticklabels(piv.index)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            val = data[i, j]
            txt = f"{val:.2f}" if np.isfinite(val) else "—"
            ax.text(j, i, txt, ha="center", va="center",
                    color="white" if np.isfinite(val) and val > 31 else "black", fontsize=8)
    fig.colorbar(im, ax=ax, label="Mean Corrupted MAE (µm)")
    ax.set_title("Mean Corrupted OOF MAE (µm) by Pipeline × Augmentation Policy")
    save_fig(fig, "fig03_m07b_augmentation_policy_heatmap")
    saved.append("fig03_m07b_augmentation_policy_heatmap")

    # 4. Perturbation Family Profiles (Top M07B vs M07A baselines)
    focus_ids = [
        "ML01__RP00__AU00", "ML01__RP02__AU00", "DL03__RP02__AU00",
        "ML05__RP05__AU04", "ML01__RP05__AU04", "ML01__RP05__AU02", "DL03__RP05__AU01",
    ]
    fam_sub = fam[fam["variant_id"].isin(focus_ids)].pivot(
        index="perturbation_family", columns="variant_id", values="mae_um"
    )
    fam_order = [
        f for f in [
            "brightness_shift", "contrast_scale", "gamma", "gaussian_smoothing",
            "gaussian_noise", "impulse_noise", "illumination_gradient",
            "downsample_interp", "combined_corruption",
        ]
        if f in fam_sub.index
    ]
    if not fam_order:
        fam_order = list(fam_sub.index)
    fam_sub = fam_sub.loc[fam_order, [c for c in focus_ids if c in fam_sub.columns]]
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    fam_sub.plot(kind="bar", ax=ax, width=0.8)
    ax.set_ylabel("OOF MAE (µm)")
    ax.set_xlabel("Perturbation Family")
    ax.set_title("Perturbation Family MAE: M07B Top Augmented Variants vs M07A Baselines")
    ax.legend(bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=7.5)
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    save_fig(fig, "fig04_m07b_perturbation_family_profiles")
    saved.append("fig04_m07b_perturbation_family_profiles")

    # 5. Zero-width vs Positive-width comparison
    zw_clean = zw[zw["condition_id"] == "CLEAN"][["variant_id", "zero_raw_mae_um"]].rename(
        columns={"zero_raw_mae_um": "zw_clean_mae"}
    )
    zw_corr = zw[zw["condition_id"] != "CLEAN"].groupby("variant_id", as_index=False)["zero_raw_mae_um"].mean().rename(
        columns={"zero_raw_mae_um": "zw_corr_mae"}
    )
    pw_corr = pw[pw["condition_id"] != "CLEAN"].groupby("variant_id", as_index=False)["pos_raw_mae_um"].mean().rename(
        columns={"pos_raw_mae_um": "pw_corr_mae"}
    )
    zp = zw_clean.merge(zw_corr, on="variant_id").merge(pw_corr, on="variant_id")
    zp = zp[zp["variant_id"].isin(focus_ids)].set_index("variant_id").reindex(
        [v for v in focus_ids if v in zp["variant_id"].values]
    )
    fig, ax = plt.subplots(figsize=(9.0, 5.0))
    zp.plot(kind="bar", ax=ax, width=0.75)
    ax.set_ylabel("MAE (µm)")
    ax.set_title("Zero-Width (n=3,167) vs Positive-Width (n=9,049) MAE")
    plt.setp(ax.get_xticklabels(), rotation=25, ha="right")
    save_fig(fig, "fig05_m07b_zero_vs_positive_width")
    saved.append("fig05_m07b_zero_vs_positive_width")

    # 6. Worst-condition MAE & Prediction Consistency
    cons_mean = cons[cons["condition_id"] != "CLEAN"].groupby("variant_id", as_index=False)["raw_mad_change_um"].mean()
    wc = agg[["variant_id", "worst_condition_mae_um", "source_phase"]].merge(cons_mean, on="variant_id")
    fig, ax = plt.subplots(figsize=(8.0, 5.2))
    for phase, col in [("INHERITED_M07A_AU00", "#1f77b4"), ("NEW_M07B", "#d62728")]:
        sub = wc[wc["source_phase"] == phase]
        ax.scatter(sub["raw_mad_change_um"], sub["worst_condition_mae_um"], c=col, label=phase, s=65, alpha=0.85)
    for _, r in wc.sort_values("worst_condition_mae_um").head(5).iterrows():
        ax.annotate(r["variant_id"], (r["raw_mad_change_um"], r["worst_condition_mae_um"]),
                    xytext=(4, 4), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("Mean Prediction Shift Under Corruption (MAD vs Clean, µm)")
    ax.set_ylabel("Worst-Condition OOF MAE (µm)")
    ax.set_title("Prediction Consistency vs Worst-Condition Robustness")
    ax.legend()
    save_fig(fig, "fig06_m07b_worst_condition_and_consistency")
    saved.append("fig06_m07b_worst_condition_and_consistency")

    # 7. Accuracy-Robustness-Efficiency
    eff_new = eff[eff["source_phase"] == "NEW_M07B"].copy()
    fig, ax = plt.subplots(figsize=(8.0, 5.0))
    for mid, col in [("ML01", "#1f77b4"), ("ML05", "#2ca02c"), ("DL03", "#d62728")]:
        sub = eff_new[eff_new["model_id"] == mid]
        ax.scatter(sub["total_elapsed_sec"], sub["mean_corrupted_mae_um"], c=col, label=mid, s=75, alpha=0.85)
    for _, r in eff_new.nsmallest(5, "mean_corrupted_mae_um").iterrows():
        ax.annotate(r["variant_id"], (r["total_elapsed_sec"], r["mean_corrupted_mae_um"]),
                    xytext=(4, 4), textcoords="offset points", fontsize=7.2)
    ax.set_xlabel("Total 3-Fold Elapsed Time (s)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("M07B Efficiency vs Robustness (17 New Augmented Variants)")
    ax.legend()
    save_fig(fig, "fig07_m07b_accuracy_robustness_efficiency")
    saved.append("fig07_m07b_accuracy_robustness_efficiency")

    return saved


def build_and_execute_notebook() -> None:
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# M07B — Controlled Training-Only Augmentation & Robust Representation Learning\n\n",
                "**Run Sequence:** Run 18 (`M07B_20261201_113741_DESKTOP-CQB09OU`)  \n",
                "**Note:** Analysis-only notebook reading persisted M07B/M07A artifacts without retraining any model.\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "from pathlib import Path\n",
                "import json\n",
                "import pandas as pd\n",
                "from IPython.display import display, Image\n\n",
                "ROOT = Path('..').resolve()\n",
                "M07B = ROOT / 'reports' / 'runs' / 'M07B_20261201_113741_DESKTOP-CQB09OU'\n",
                "METRICS = M07B / 'metrics'\n",
                "FIGS = M07B / 'figures'\n",
                "recomp = json.loads((M07B / 'verification' / 'M07B_METRIC_RECOMPUTATION.json').read_text())\n",
                "print('Recomputation verification:', recomp)\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "agg = pd.read_csv(METRICS / 'M07B_OOF_AGGREGATE_RAW.csv').sort_values('mean_corrupted_mae_um')\n",
                "display(agg[['variant_id', 'source_phase', 'clean_mae_um', 'mean_corrupted_mae_um', 'worst_condition_mae_um', 'worst_condition_id']].head(12))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "fb = pd.read_csv(METRICS / 'M07B_PARETO_BALANCED_DESIGN.csv')\n",
                "print('=== Frontier B (Balanced Design, n=25) ===')\n",
                "display(fb[fb['pareto_frontier_b']][['variant_id', 'source_phase', 'clean_mae_um', 'mean_corrupted_mae_um', 'worst_condition_mae_um']].sort_values('mean_corrupted_mae_um'))\n\n",
                "fc = pd.read_csv(METRICS / 'M07B_PARETO_M07A_M07B_COMBINED.csv')\n",
                "print('=== Frontier C (Combined M07A + M07B, n=41) ===')\n",
                "display(fc[fc['pareto_frontier_c']][['variant_id', 'source_phase', 'clean_mae_um', 'mean_corrupted_mae_um', 'worst_condition_mae_um']].sort_values('mean_corrupted_mae_um'))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "matched = pd.read_csv(METRICS / 'M07B_MATCHED_AU00_COMPARISON.csv')\n",
                "display(matched[['variant_id', 'baseline_id', 'delta_clean_mae_um', 'delta_mean_corrupted_mae_um', 'delta_worst_mae_um', 'tradeoff_category']].sort_values('delta_mean_corrupted_mae_um'))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "for stem in ['fig01_m07b_pareto_balanced_design', 'fig02_m07b_pareto_combined_m07a_m07b', 'fig03_m07b_augmentation_policy_heatmap', 'fig04_m07b_perturbation_family_profiles']:\n",
                "    p = FIGS / f'{stem}.png'\n",
                "    if p.exists():\n",
                "        display(Image(filename=str(p)))\n",
            ],
        },
    ]

    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    NB_PATH.parent.mkdir(parents=True, exist_ok=True)
    NB_PATH.write_text(json.dumps(nb, indent=2), encoding="utf-8")

    # Execute notebook in-place using jupyter nbconvert if available, else nbclient
    cmd = [
        sys.executable, "-m", "jupyter", "nbconvert",
        "--to", "notebook", "--execute", "--inplace", str(NB_PATH),
    ]
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, timeout=180)
    if res.returncode != 0:
        raise RuntimeError(f"Notebook execution failed: {res.stderr}")


def main() -> None:
    fold_df = populate_fold_level_effects()
    figs = generate_figures()
    build_and_execute_notebook()
    print(json.dumps({"fold_effects_rows": len(fold_df), "figures": figs, "notebook": str(NB_PATH)}, indent=2))


if __name__ == "__main__":
    main()
