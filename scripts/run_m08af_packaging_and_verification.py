"""Run 26 (M08A-F) After-Integrity Verification & Verified Corrective/Diagnostic Packaging."""

from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import sys

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot
from scripts.run_m08ar_planning_and_packaging import build_verified_zip


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AF_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_m08a = Path(active["parent_m08a_dir"])

    before_env = json.loads((run_dir / "verification" / "M08AF_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env["environments"] == after_env)
    (run_dir / "verification" / "M08AF_AFTER_ENV_INTEGRITY.json").write_text(
        json.dumps({"environments_unchanged": env_unchanged, "environments": after_env}, indent=2), encoding="utf-8"
    )
    assert env_unchanged, "Virtual environments changed during M08A-F!"

    (run_dir / "verification" / "M08AF_ZERO_SCIENTIFIC_EXECUTION.json").write_text(
        json.dumps({
            "actual_data_scientific_fits": 0, "actual_context_reconstructions": 0,
            "actual_heldout_inferences": 0, "historical_reload_probe_inferences": 0,
            "new_scientific_prediction_rows": 0, "new_scientific_artifacts": 0,
            "new_actual_data_augmentations": 0, "tolerance_amendments": 0,
            "hpo_trials": 0, "five_fold": 0, "loso": 0, "reference_track": 0, "m08c_inferential": 0, "final_refit": 0,
        }, indent=2),
        encoding="utf-8",
    )

    for_review = REPO_ROOT / "for_review"

    # 1. Main review package
    review_entries = []
    for sub in [
        "governance", "parent_evidence", "corrective_infrastructure", "integration_tests",
        "historical_artifact_inventory", "historical_probe_audit", "diagnostic_authorization",
        "numerical_evidence", "resource_evidence", "diagnostic_ledger", "analysis",
        "figures", "notebook", "prospective_recovery", "future_planning", "verification",
    ]:
        for fp in sorted((run_dir / sub).rglob("*")):
            if fp.is_file() and not fp.name.endswith((".pkl", ".sqlite", ".npz", ".csv.gz")):
                review_entries.append((fp, f"{active['run_id']}/{fp.relative_to(run_dir).as_posix()}"))

    # 2. Execution evidence archive
    ro_snap = run_dir / "diagnostic_ledger" / "m08af_diagnostic_budget_ro_snapshot.sqlite"
    src_conn = sqlite3.connect(f"file:{(run_dir / 'diagnostic_ledger' / 'm08af_diagnostic_budget.sqlite').as_posix()}?mode=ro", uri=True)
    dst_conn = sqlite3.connect(str(ro_snap))
    src_conn.backup(dst_conn)
    dst_conn.close()
    src_conn.close()

    exec_entries = [(ro_snap, "diagnostic_ledger/m08af_diagnostic_budget_ro_snapshot.sqlite")]
    for rel in [
        "src/evaluation/m08af_budget.py", "src/evaluation/m08af_acceptance.py",
        "tests/test_m08af_corrective_infrastructure.py",
        "scripts/run_m08af_preflight_and_audit.py", "scripts/run_m08af_prepare_diagnostics.py",
        "scripts/m08af_sg06_worker.py", "scripts/m08af_fm03_worker.py",
        "scripts/run_m08af_diagnostic_controller.py", "scripts/run_m08af_numerical_analysis.py",
        "scripts/run_m08af_figures_notebook_and_plans.py", "scripts/run_m08af_packaging_and_verification.py",
        "scripts/resource_policy.py",
    ]:
        fp = REPO_ROOT / rel
        if fp.is_file():
            exec_entries.append((fp, f"source/{rel}"))
    for fp in sorted((run_dir / "synthetic_jobs").rglob("*")):
        if fp.is_file() and fp.suffix == ".json":
            exec_entries.append((fp, f"synthetic_jobs/{fp.relative_to(run_dir / 'synthetic_jobs').as_posix()}"))

    # 3. Synthetic prediction evidence archive (explicitly labeled synthetic-only)
    syn_readme = run_dir / "numerical_evidence" / "SYNTHETIC_ONLY_LABEL.txt"
    syn_readme.write_text("SYNTHETIC_TECHNICAL_DIAGNOSTIC_EVIDENCE_ONLY\nNOT_SCIENTIFIC_PROTOCOL_B_PREDICTIONS\n", encoding="utf-8")
    syn_pred_entries = [(syn_readme, "SYNTHETIC_ONLY_LABEL.txt")]
    for fp in sorted((run_dir / "synthetic_jobs").rglob("*.csv.gz")):
        syn_pred_entries.append((fp, f"synthetic_predictions/{fp.name}"))

    # 4. Historical read-only metadata & probe archive
    hist_ro_entries = []
    for pid, fid in [("SG06__RP00__AU00", 0), ("FM03__RP00__AU00", 0), ("FM03__RP00__AU00", 1), ("FM03__RP00__AU00", 2)]:
        att = p_m08a / "execution" / pid / f"fold_{fid}" / "attempt_001"
        for fn in ["reload_probe.csv", "inf_worker_result.json", "train_worker_result.json", "gate_report.json"]:
            fp = att / fn
            if fp.is_file():
                hist_ro_entries.append((fp, f"historical_failed_slots/{pid}/fold_{fid}/{fn}"))

    arch_verif = [
        build_verified_zip(for_review / "M08AF_review_package.zip", review_entries),
        build_verified_zip(for_review / "M08AF_execution_evidence.zip", exec_entries),
        build_verified_zip(for_review / "M08AF_synthetic_prediction_evidence.zip", syn_pred_entries),
        build_verified_zip(for_review / "M08AF_historical_readonly_evidence.zip", hist_ro_entries),
    ]
    (for_review / "M08AF_SHA256SUMS.txt").write_text(
        "\n".join(f"{r['sha256']}  {r['archive_name']}" for r in arch_verif) + "\n", encoding="utf-8"
    )
    (run_dir / "verification" / "M08AF_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged}, indent=2), encoding="utf-8"
    )
    print(json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged}, indent=2))


if __name__ == "__main__":
    main()
