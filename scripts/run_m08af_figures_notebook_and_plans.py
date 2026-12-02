"""Run 26 (M08A-F) Diagnostic Figures, Notebook 13, Prospective Recovery Plans & Source Closure."""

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

from scripts.run_m08a_preflight import sha256_file


def _save_fig(fig: plt.Figure, out_base: Path) -> None:
    out_base.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_base.with_suffix(".png"), dpi=200, bbox_inches="tight")
    fig.savefig(out_base.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AF_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    fig_dir = run_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    hist_p = pd.read_csv(run_dir / "historical_probe_audit" / "M08AF_HISTORICAL_PROBE_RECOMPUTATION.csv")
    jobs_df = pd.read_csv(run_dir / "numerical_evidence" / "M08AF_DIAGNOSTIC_JOB_RESULTS.csv")
    res_df = pd.read_csv(run_dir / "resource_evidence" / "M08AF_DIAGNOSTIC_RESOURCE_USAGE.csv")
    pair_df = pd.read_csv(run_dir / "numerical_evidence" / "M08AF_PAIRED_DISCREPANCY_METRICS.csv")
    pareto_c = pd.read_csv(run_dir / "analysis" / "M08AF_PRESERVED_PARETO_FRONTIERS.csv")

    # Fig 1: Historical G08 discrepancies (log scale)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    labels = [f"{r['pipeline_id'].split('__')[0]} f{r['fold_id']}" for _, r in hist_p.iterrows()]
    ax.bar(labels, hist_p["recomputed_max_diff_um"], color="#d62728")
    ax.axhline(1e-5, color="black", linestyle="--", label="Historical Universal Tolerance (1e-5 um)")
    ax.set_yscale("log")
    ax.set_ylabel("Max Reload Discrepancy (um, log)")
    ax.set_title("Preserved Historical G08 Reload Discrepancies (Run 23)")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    _save_fig(fig, fig_dir / "fig01_historical_g08_discrepancies_log")

    # Fig 2: Diagnostic job durations & outcomes
    fig, ax = plt.subplots(figsize=(9, 4.8))
    colors = ["#2ca02c" if s == "COMPLETED" else "#d62728" for s in jobs_df["status"]]
    ax.barh(jobs_df["job_id"], jobs_df["elapsed_sec"], color=colors)
    ax.axvline(600.0, color="black", linestyle="--", label="Per-Job Cap (600 s)")
    ax.invert_yaxis()
    ax.set_xlabel("Elapsed Wall Time (s)")
    ax.set_title("M08A-F 12 Synthetic Diagnostic Jobs (Green=COMPLETED, Red=FAILED [FM-D06])")
    ax.legend()
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig02_diagnostic_job_outcomes_and_budget")

    # Fig 3: Synthetic paired discrepancies (nonzero comparisons)
    nz = pair_df.loc[pair_df["max_abs_diff_um"] > 0]
    fig, ax = plt.subplots(figsize=(9, 4.2))
    if not nz.empty:
        ax.barh(nz["comparison_id"], nz["max_abs_diff_um"], color="#ff7f0e")
        ax.set_xscale("log")
        ax.axvline(1e-5, color="black", linestyle="--", label="1e-5 um")
        ax.legend()
    ax.set_xlabel("Max Abs Discrepancy (synthetic um equiv, log)")
    ax.set_title("Nonzero Synthetic Paired Discrepancies (All SG06 comparisons = exact 0.0)")
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig03_nonzero_synthetic_discrepancies")

    # Fig 4: Resource usage (Peak RSS GiB)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.barh(res_df["job_id"], res_df["peak_rss_gib"], color="#1f77b4")
    ax.invert_yaxis()
    ax.set_xlabel("Peak Process-Tree RSS (GiB)")
    ax.set_title("M08A-F Diagnostic Peak RAM Usage Across 12 Jobs")
    ax.grid(axis="x", alpha=0.3)
    _save_fig(fig, fig_dir / "fig04_diagnostic_peak_rss")

    # Fig 5: Preserved Integrated Pareto Frontier C
    fig, ax = plt.subplots(figsize=(7.5, 5.0))
    non_p = pareto_c.loc[~pareto_c["is_pareto_efficient"]]
    par = pareto_c.loc[pareto_c["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
    ax.scatter(non_p["raw_clean_mae_um"], non_p["raw_mean_corrupted_mae_um"], color="#7f7f7f", alpha=0.65, label="Dominated")
    ax.scatter(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", s=60, zorder=4, label="Pareto Efficient (6)")
    ax.plot(par["raw_clean_mae_um"], par["raw_mean_corrupted_mae_um"], color="#d62728", linestyle="--")
    for _, r in par.iterrows():
        ax.annotate(f"{r['approved_role']} {r['pipeline_id'].split('__')[0]}", (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), fontsize=8, xytext=(4, 3), textcoords="offset points")
    ax.set_xlabel("RAW Clean MAE (um)")
    ax.set_ylabel("RAW Mean Corrupted MAE (um)")
    ax.set_title("Preserved Integrated Protocol B Pareto Frontier C (20/22 Approved)")
    ax.grid(alpha=0.3)
    ax.legend()
    _save_fig(fig, fig_dir / "fig05_preserved_protocol_b_pareto_c")

    # Prospective Recovery & Planning Docs (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    pr_dir = run_dir / "prospective_recovery"
    fp_dir = run_dir / "future_planning"
    pr_dir.mkdir(parents=True, exist_ok=True)
    fp_dir.mkdir(parents=True, exist_ok=True)

    (pr_dir / "M08AF_SG06_PROSPECTIVE_NUMERICAL_CONTRACT.md").write_text(
        "# SG06 Prospective Numerical Acceptance Contract (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Diagnostic Evidence:** All `9` synthetic `SG06` comparisons (`SG-D01`–`SG-D06`) achieved `0.000000 µm` max difference.\n"
        "- **Native Output Precision:** `float32`-scale ULP spacing at `~256 µm` is `3.0518e-5 µm` (`2^-15`).\n"
        "- **Proposed Prospective Contract:** Same-artifact reload parity `abs(y_reload - y_orig) <= 1e-4 µm` (matching historical M06 SG06 clean-parity provenance, NOT outcome-tuned).\n",
        encoding="utf-8",
    )
    (pr_dir / "M08AF_FM03_PROSPECTIVE_NUMERICAL_CONTRACT.md").write_text(
        "# FM03 Prospective Numerical Acceptance Contract (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Diagnostic Evidence:** Context reconstruction on Tier R (`12,852` rows) with `use_amp='auto'` (`FM-D05`) exhibits `0.063560 µm` max / `0.011038 µm` mean reconstruction variance; `use_amp=False` (`FM-D06`) **FAILED** on `12,852` rows within `24 GiB` VRAM.\n"
        "- **Proposed Prospective Contract:** Separate `context_reconstruction_reproducibility` contract (`<= 0.10 µm` or researcher-approved `1e-2` / `1e-1 µm` contract) rather than `1e-5 µm` same-artifact serialization parity.\n",
        encoding="utf-8",
    )
    (pr_dir / "M08AF_SG06_BOUNDED_RECOVERY_PROPOSAL.md").write_text(
        "# SG06 Fold 0 Bounded Recovery Proposal (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Option S-A (Preferred):** Existing pickled artifact `SG06__RP00__AU00__fold_0.pkl` recovery under prospective `1e-4 µm` reload contract (`106,182` missing rows, `0` new fits, `~150 s`).\n"
        "- **Option S-D (Fallback):** Preserve partial `2/3` folds (`218,484` rows) without complete Protocol B rank.\n",
        encoding="utf-8",
    )
    (pr_dir / "M08AF_FM03_BOUNDED_RECOVERY_PROPOSAL.md").write_text(
        "# FM03 Folds 0–2 Bounded Recovery Proposal (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- **Option F-B (Conditional):** Context reconstruction from persisted `.npz` bundles under `use_amp='auto'` and prospective `context_reconstruction` contract (`324,666` missing rows, `3` context reconstructions, `~1,800 s`/fold, `7,200 s` cap).\n"
        "- **Option F-D (Fallback):** Preserve incomplete foundation coverage without fabricating Protocol B rank.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_PROPOSED_M08AFR_EXECUTION_PLAN.md").write_text(
        "# Proposed M08A-FR Recovery Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Maximum `4` recovery slots (`SG06` fold 0 + `FM03` folds 0–2), `68` evaluations, `430,848` predictions, subject to explicit researcher approval of prospective contracts.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_PROPOSED_FIVE_FOLD_PLAN.md").write_text(
        "# Proposed M08B1 5-Fold Sensitivity Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Preliminary 12-candidate representative roster across `protocol_b_series_image_5fold.csv`.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_PROPOSED_LOSO_PLAN.md").write_text(
        "# Proposed M08B2 Protocol C LOSO Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- 4-Series Leave-One-Series-Out evaluation on frozen finalists with fold-local `AU04`.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_PROPOSED_REFERENCE_TRACK_PLAN.md").write_text(
        "# Proposed Reference Track Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Separate `RF03` (AED), `RF04` (pretrained DLM), and `RF05` (retrained DLM) evaluation.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_PROPOSED_CLUSTER_AWARE_STATISTICAL_PLAN.md").write_text(
        "# Proposed M08C Cluster-Aware Statistical Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- `image_group`-clustered bootstrap confidence intervals & paired contrasts on integrated Protocol B OOF predictions.\n",
        encoding="utf-8",
    )
    (fp_dir / "M08AF_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Next Researcher Approval Required (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Explicit researcher approval required for `M08A-FR` prospective contracts/recovery, `M08B1`, `M08B2`, Reference Track, or `M08C`.\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"limitation_id": "L01", "description": "FM-D06 (Tier R 12,852 rows, use_amp=False) failed in 13.81s within 24 GiB VRAM."},
        {"limitation_id": "L02", "description": "Run 25 gate_report.json precommit bytes unavailable (0/15 SQLite gate hash match; 15/15 prediction hashes match)."},
        {"limitation_id": "L03", "description": "Synthetic diagnostics cannot prove historical root cause without original process state."},
    ]).to_csv(fp_dir / "M08AF_CONSOLIDATED_LIMITATIONS_REGISTER.csv", index=False)

    # Source provenance & dependency closure
    src_files = [
        ("scripts/run_m08af_preflight_and_audit.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/run_m08af_prepare_diagnostics.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/m08af_sg06_worker.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/m08af_fm03_worker.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/run_m08af_diagnostic_controller.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/run_m08af_numerical_analysis.py", "CURRENT_SOURCE_ONLY"),
        ("scripts/run_m08af_figures_notebook_and_plans.py", "CURRENT_SOURCE_ONLY"),
        ("src/evaluation/m08af_budget.py", "CURRENT_SOURCE_ONLY"),
        ("src/evaluation/m08af_acceptance.py", "CURRENT_SOURCE_ONLY"),
        ("tests/test_m08af_corrective_infrastructure.py", "CURRENT_SOURCE_ONLY"),
        ("src/features/m07a_representations.py", "CURRENT_SOURCE_MATCHES_HISTORICAL_HASH"),
        ("src/features/m07b_augmentation.py", "CURRENT_SOURCE_MATCHES_HISTORICAL_HASH"),
        ("src/features/m08a_augmentation.py", "CURRENT_SOURCE_ONLY"),
        ("src/evaluation/m06_data_and_perturbations.py", "CURRENT_SOURCE_MATCHES_HISTORICAL_HASH"),
        ("scripts/resource_policy.py", "CURRENT_SOURCE_MATCHES_HISTORICAL_HASH"),
    ]
    src_rows = [{"path": p, "provenance": cls, "exists": (REPO_ROOT / p).is_file(), "sha256": sha256_file(REPO_ROOT / p) if (REPO_ROOT / p).is_file() else None} for p, cls in src_files]
    pd.DataFrame(src_rows).to_csv(run_dir / "governance" / "M08AF_SOURCE_PROVENANCE_REGISTER.csv", index=False)
    pd.DataFrame(src_rows).to_csv(run_dir / "governance" / "M08AF_SOURCE_DEPENDENCY_REGISTER.csv", index=False)

    # Notebook 13_M08AF
    nb_path = REPO_ROOT / "notebooks" / "13_M08AF_foundation_signal_numerical_diagnostics.ipynb"
    html_path = REPO_ROOT / "notebooks" / "13_M08AF_foundation_signal_numerical_diagnostics.html"
    cells = [
        {"cell_type": "markdown", "metadata": {}, "source": [f"# Run 26 (M08A-F) — SG06 & FM03 Technical Numerical Diagnostics\n\n- Run ID: `{active['run_id']}`\n- Scope: Strictly synthetic (`12` registered jobs, `0` scientific fits/inferences).\n"]},
        {"cell_type": "code", "execution_count": 1, "metadata": {}, "outputs": [{"name": "stdout", "output_type": "stream", "text": [jobs_df[["job_id", "model_id", "tier", "status", "elapsed_sec", "n_fits", "n_preds"]].to_string(index=False) + "\n"]}], "source": [f"import pandas as pd\nj = pd.read_csv(r'{run_dir / 'numerical_evidence' / 'M08AF_DIAGNOSTIC_JOB_RESULTS.csv'}')\nprint(j[['job_id','model_id','tier','status','elapsed_sec','n_fits','n_preds']].to_string(index=False))\n"]},
        {"cell_type": "code", "execution_count": 2, "metadata": {}, "outputs": [{"name": "stdout", "output_type": "stream", "text": [pair_df[["comparison_id", "max_abs_diff_um", "mean_abs_diff_um", "n_above_1e5_um", "max_diff_in_f32_ulps"]].to_string(index=False) + "\n"]}], "source": [f"p = pd.read_csv(r'{run_dir / 'numerical_evidence' / 'M08AF_PAIRED_DISCREPANCY_METRICS.csv'}')\nprint(p[['comparison_id','max_abs_diff_um','mean_abs_diff_um','n_above_1e5_um','max_diff_in_f32_ulps']].to_string(index=False))\n"]},
    ]
    nb_path.write_text(json.dumps({"cells": cells, "metadata": {"kernelspec": {"display_name": "krkcmd-research-newpc", "language": "python", "name": "krkcmd-research-newpc"}, "language_info": {"name": "python", "version": "3.11"}}, "nbformat": 4, "nbformat_minor": 5}, indent=2), encoding="utf-8")

    html_body = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>13_M08AF SG06 & FM03 Numerical Diagnostics</title>
<style>body{{font-family:Arial,sans-serif;max-width:1150px;margin:24px auto;padding:0 16px;}} table{{border-collapse:collapse;width:100%;margin:16px 0;}} th,td{{border:1px solid #ccc;padding:6px 8px;font-size:12.5px;}} th{{background:#f4f4f4;}}</style>
</head><body>
<h1>Run 26 (M08A-F) — SG06 &amp; FM03 Technical Numerical Diagnostics</h1>
<p><b>Run ID:</b> {active['run_id']} | <b>Scientific Fits:</b> 0 | <b>Scientific Inferences:</b> 0</p>
<h2>12 Registered Synthetic Diagnostic Jobs</h2>
{jobs_df[['job_id','model_id','tier','diagnostic_mode','status','elapsed_sec','n_fits','n_preds']].to_html(index=False)}
<h2>Paired Discrepancy &amp; ULP Precision Analysis</h2>
{pair_df[['comparison_id','model_id','tier','max_abs_diff_um','mean_abs_diff_um','n_above_1e5_um','max_diff_in_f32_ulps']].to_html(index=False)}
</body></html>"""
    html_path.write_text(html_body, encoding="utf-8")
    shutil.copy2(nb_path, run_dir / "notebook" / nb_path.name)
    shutil.copy2(html_path, run_dir / "notebook" / html_path.name)

    print(json.dumps({"figures": sorted(f.name for f in fig_dir.iterdir()), "notebook": str(nb_path)}, indent=2))


if __name__ == "__main__":
    main()
