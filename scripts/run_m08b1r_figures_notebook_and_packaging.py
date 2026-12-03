"""Run 29 (M08B1-R) Figures, Notebook 16 Execution, Future Planning, Env/Protection Check & Verified ZIPs."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat as nbf
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from scripts.run_m08ar_planning_and_packaging import build_verified_zip

LOSO_MANIFEST = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"


def _save(fig, stem: Path) -> None:
    stem.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(stem.with_suffix(".png"), dpi=220, bbox_inches="tight")
    fig.savefig(stem.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def _add_tree(entries: List[Tuple[Path, str]], base_dir: Path, arc_prefix: str, *, exclude_suffixes: Tuple[str, ...] = (".csv.gz", ".pkl", ".pt", ".npz")) -> None:
    if not base_dir.is_dir():
        return
    for p in sorted(base_dir.rglob("*")):
        if p.is_file() and not any(p.name.endswith(s) for s in exclude_suffixes):
            entries.append((p, f"{arc_prefix}/{p.relative_to(base_dir).as_posix()}"))


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1R_RUN.txt").read_text(encoding="utf-8").strip())
    fig_dir = run_dir / "figures"
    sa_dir = run_dir / "scientific_analysis"
    se_dir = run_dir / "sensitivity_analysis"
    fp_dir = run_dir / "future_planning"
    fp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Figures from actual available evidence
    att_df = pd.read_csv(run_dir / "persistent_ledger" / "M08B1R_ATTEMPT_REGISTER.csv")
    ft_df = pd.read_csv(run_dir / "historical_audit" / "M08B1R_RUN28_FAILED_ATTEMPT_TIME_RECONCILIATION.csv")
    raw_df = pd.read_csv(sa_dir / "M08B1R_COMPLETE_RAW_METRICS.csv")
    pc5 = pd.read_csv(se_dir / "M08B1R_PARETO_FRONTIER_C5.csv")

    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.bar(["Preserved Complete (10)", "Preserved FM03 Partial (4/5)", "New HY03 (0/5)", "Missing (HY03+FM03 F0)"], [3246660, 259488, 0, 389844], color=["#1b9e77", "#2b8cbe", "#de2d26", "#888888"])
    ax.set_ylabel("Prediction Rows")
    ax.set_title("Run 29 Integrated 5-Fold Coverage (HY03 Recovery Failed)")
    plt.xticks(rotation=15, ha="right")
    _save(fig, fig_dir / "fig01_coverage")

    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.bar(att_df["slot_id"], att_df["complete_elapsed_sec"], color="#de2d26")
    ax.set_ylabel("Measured Failed Elapsed (s)")
    ax.set_title("HY03 Recovery Slots: BLOCKED_FITTED_STATE (KeyError: 'mean')")
    _save(fig, fig_dir / "fig02_hy03_failed_timing")

    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.barh(ft_df["slot_id"], ft_df["derived_elapsed_sec"].fillna(0.0), color="#7570b3")
    ax.set_xlabel("Derived Elapsed Seconds (Run 28 Timestamps)")
    ax.set_title("Run 28 Failed-Attempt Timing Reconciliation")
    _save(fig, fig_dir / "fig03_run28_failed_timing")

    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    s_c = raw_df.sort_values("raw_clean_mae_um")
    ax.barh(s_c["pipeline_id"], s_c["raw_clean_mae_um"], color="#1b9e77")
    ax.invert_yaxis()
    ax.set_xlabel("RAW CLEAN MAE (um)")
    ax.set_title("Preserved 10/12 Complete 5-Fold CLEAN RAW MAE")
    _save(fig, fig_dir / "fig04_preserved_clean_mae")

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    dom = pc5.loc[~pc5["is_pareto_efficient"]]
    eff = pc5.loc[pc5["is_pareto_efficient"]].sort_values("raw_clean_mae_um")
    ax.scatter(dom["raw_clean_mae_um"], dom["raw_mean_corrupted_mae_um"], c="#888888", label="Dominated")
    ax.scatter(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], c="#d95f02", s=75, label="Pareto C5 (Preserved)")
    ax.plot(eff["raw_clean_mae_um"], eff["raw_mean_corrupted_mae_um"], "--", color="#d95f02")
    for _, r in pc5.iterrows():
        ax.annotate(r["role_id"], (r["raw_clean_mae_um"], r["raw_mean_corrupted_mae_um"]), fontsize=8, xytext=(4, 4), textcoords="offset points")
    ax.set_xlabel("RAW CLEAN MAE (um)")
    ax.set_ylabel("RAW Mean Corrupted MAE (um)")
    ax.set_title("Preserved 10-Pipeline Five-Fold Pareto Frontier C5")
    ax.legend()
    _save(fig, fig_dir / "fig05_preserved_pareto_c5")

    # 2. Future planning deliverables (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    loso_df = pd.read_csv(LOSO_MANIFEST)
    loso_counts = loso_df["Series"].value_counts().to_dict()
    pd.DataFrame([
        {"role_id": r["role_id"], "pipeline_id": r["pipeline_id"], "proposed_for_m08b2_loso": True, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"}
        for _, r in raw_df.iterrows() if r["role_id"] in {"E01/B01", "E05", "E07", "E10", "E09", "B11"}
    ] + [
        {"role_id": "E06", "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "proposed_for_m08b2_loso": True, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION (pending recovery/fix)"},
        {"role_id": "B09", "pipeline_id": "FM03__RP00__AU00", "proposed_for_m08b2_loso": True, "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION (pending G08 stability)"},
    ]).to_csv(fp_dir / "M08B1R_PROPOSED_M08B2_FINALIST_ROSTER.csv", index=False)
    pd.DataFrame([{"series": s, "held_out_rows": int(n), "fitting_rows": int(19098 - n), "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"} for s, n in sorted(loso_counts.items())]).to_csv(
        fp_dir / "M08B1R_PROPOSED_LOSO_RESOURCE_PLAN.csv", index=False
    )
    (fp_dir / "M08B1R_PROPOSED_LOSO_PLAN.md").write_text("# Proposed M08B2 LOSO Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n", encoding="utf-8")
    (fp_dir / "M08B1R_PROPOSED_REFERENCE_TRACK_PLAN.md").write_text("# Proposed Reference Track Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n", encoding="utf-8")
    (fp_dir / "M08B1R_PROPOSED_CLUSTER_AWARE_STATISTICAL_PLAN.md").write_text("# Proposed Cluster-Aware Statistical Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n", encoding="utf-8")
    (fp_dir / "M08B1R_PROPOSED_NEXT_COMPUTE_BUDGET.yaml").write_text("status: PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION\n", encoding="utf-8")
    (fp_dir / "M08B1R_NEXT_RESEARCHER_APPROVAL_REQUIRED.md").write_text("# Researcher Approval Required\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n", encoding="utf-8")

    # 3. Notebook 16 creation, execution (krkcmd-research-newpc) & HTML export
    nb_path = REPO_ROOT / "notebooks" / "16_M08B1R_hy03_artifact_recovery_and_integrated_sensitivity.ipynb"
    nb = nbf.v4.new_notebook()
    nb.cells = [
        nbf.v4.new_markdown_cell("# Notebook 16 — M08B1-R HY03 Artifact Recovery Audit & Preserved Five-Fold Sensitivity\n\nReads actual Run 29 audit, ledger, and preserved Run 28 evidence."),
        nbf.v4.new_code_cell(
            f"from pathlib import Path\nimport json, pandas as pd\n"
            f"run_dir = Path(r'{run_dir}')\n"
            f"display(pd.read_csv(run_dir / 'persistent_ledger' / 'M08B1R_ATTEMPT_REGISTER.csv')[['slot_id','state','complete_elapsed_sec','loads_started','loads_completed']])\n"
            f"print(json.loads((run_dir / 'persistent_ledger' / 'M08B1R_BUDGET_RECONCILIATION.json').read_text()))"
        ),
        nbf.v4.new_code_cell(
            "display(pd.read_csv(run_dir / 'historical_audit' / 'M08B1R_RUN28_FAILED_ATTEMPT_TIME_RECONCILIATION.csv'))\n"
            "display(pd.read_csv(run_dir / 'artifact_inventory' / 'M08B1R_HY03_ARTIFACT_INVENTORY.csv')[['recovery_slot_id','size_bytes','actual_sha256','eligible']])"
        ),
        nbf.v4.new_code_cell(
            "cov = json.loads((run_dir / 'independent_verification' / 'M08B1R_INTEGRATED_SCIENTIFIC_COVERAGE.json').read_text())\n"
            "print('Integrated coverage:', cov)\n"
            "display(pd.read_csv(run_dir / 'scientific_analysis' / 'M08B1R_COMPLETE_RAW_METRICS.csv'))"
        ),
    ]
    nbf.write(nb, str(nb_path))
    py_exe = REPO_ROOT / ".venv" / "Scripts" / "python.exe"
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--ExecutePreprocessor.kernel_name=krkcmd-research-newpc", "--inplace", str(nb_path)], check=True)
    subprocess.run([str(py_exe), "-m", "jupyter", "nbconvert", "--to", "html", "--output-dir", str(run_dir / "notebook"), str(nb_path)], check=True)

    # 4. After-env & historical protection verification
    before_env = json.loads((run_dir / "resource_evidence" / "M08B1R_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))["environments"]
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env == after_env)
    assert env_unchanged
    (run_dir / "resource_evidence" / "M08B1R_AFTER_ENV_INTEGRITY.json").write_text(json.dumps({"before_equals_after": env_unchanged, "environments": after_env}, indent=2), encoding="utf-8")

    baseline = json.loads((run_dir / "historical_audit" / "M08B1R_HISTORICAL_PROTECTION_BASELINE.json").read_text(encoding="utf-8"))["protected_files"]
    prot_ok = all(sha256_file(Path(r["path"])) == r["sha256"] for r in baseline if r["exists"])
    assert prot_ok
    (run_dir / "historical_audit" / "M08B1R_HISTORICAL_PROTECTION_AFTER.json").write_text(json.dumps({"all_protected_unchanged": prot_ok, "env_unchanged": env_unchanged}, indent=2), encoding="utf-8")

    # 5. Verified ZIP packaging (including explicit zero-evidence HY03 prediction manifest & rejected evidence)
    for_review = REPO_ROOT / "for_review"
    for_review.mkdir(parents=True, exist_ok=True)

    zero_pred_manifest = run_dir / "predictions" / "M08B1R_ZERO_PREDICTION_MANIFEST.json"
    zero_pred_manifest.write_text(json.dumps({"new_accepted_rows": 0, "reason": "All 5 HY03 recovery slots failed at BLOCKED_FITTED_STATE (KeyError: 'mean')"}, indent=2), encoding="utf-8")

    rev_entries: List[Tuple[Path, str]] = []
    for sub in ("governance", "parent_evidence", "historical_audit", "artifact_inventory", "authorization", "frozen_contracts", "evaluation_identity", "feasibility", "independent_verification", "scientific_analysis", "sensitivity_analysis", "figures", "notebook", "future_planning"):
        _add_tree(rev_entries, run_dir / sub, sub)
    rev_entries.append((nb_path, f"notebook/{nb_path.name}"))

    exec_entries: List[Tuple[Path, str]] = []
    for sub in ("source_snapshots", "integration_tests", "persistent_ledger", "attempts", "resource_evidence"):
        _add_tree(exec_entries, run_dir / sub, sub, exclude_suffixes=())
    for py_p in [
        REPO_ROOT / "scripts" / "run_m08b1r_stage_abc_audit.py",
        REPO_ROOT / "scripts" / "run_m08b1r_controller.py",
        REPO_ROOT / "scripts" / "m08b1r_hy03_worker.py",
        REPO_ROOT / "scripts" / "m08b1r_scoring_worker.py",
        REPO_ROOT / "scripts" / "run_m08b1r_analysis_and_closure.py",
        REPO_ROOT / "scripts" / "run_m08b1r_figures_notebook_and_packaging.py",
        REPO_ROOT / "src" / "evaluation" / "m08b1r_ledger.py",
        REPO_ROOT / "src" / "evaluation" / "m08b1r_gates.py",
        REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py",
        REPO_ROOT / "tests" / "test_m08b1r_controller_integration.py",
    ]:
        if py_p.is_file():
            exec_entries.append((py_p, f"actual_source/{py_p.relative_to(REPO_ROOT).as_posix()}"))

    probe_entries: List[Tuple[Path, str]] = [(run_dir / "numerical_probes" / "M08B1R_SYNTHETIC_PROBE_MANIFEST.json", "M08B1R_SYNTHETIC_PROBE_MANIFEST.json"), (zero_pred_manifest, "M08B1R_ZERO_PREDICTION_MANIFEST.json")]
    art_id_entries: List[Tuple[Path, str]] = []
    _add_tree(art_id_entries, run_dir / "artifact_inventory", "artifact_inventory")
    rej_entries: List[Tuple[Path, str]] = []
    _add_tree(rej_entries, run_dir / "rejected_evidence", "rejected_evidence")
    _add_tree(rej_entries, run_dir / "attempts", "attempts", exclude_suffixes=())

    archives_meta = []
    for zname, entries in [
        ("M08B1R_review_package.zip", rev_entries),
        ("M08B1R_execution_evidence.zip", exec_entries),
        ("M08B1R_prediction_evidence_HY03.zip", [(zero_pred_manifest, "M08B1R_ZERO_PREDICTION_MANIFEST.json")]),
        ("M08B1R_numerical_probe_evidence.zip", probe_entries),
        ("M08B1R_artifact_identity_evidence.zip", art_id_entries),
        ("M08B1R_rejected_evidence.zip", rej_entries),
    ]:
        zp = for_review / zname
        res = build_verified_zip(zp, entries)
        archives_meta.append({"archive": zname, **res})
        print(f"Verified ZIP: {zname} | entries={res['member_count']} | size={res['size_bytes']} | sha256={res['sha256']}")

    (for_review / "M08B1R_SHA256SUMS.txt").write_text("\n".join(f"{a['sha256']}  {a['archive']}" for a in archives_meta) + "\n", encoding="utf-8")
    (run_dir / "independent_verification" / "M08B1R_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(json.dumps({"archives": archives_meta}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
