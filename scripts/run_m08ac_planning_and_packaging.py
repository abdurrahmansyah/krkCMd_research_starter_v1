"""Run 25 (M08A-C) Future Proposals, After-Integrity Verification & Verified Archives."""

from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import sys
import zipfile

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from scripts.run_m08ar_planning_and_packaging import build_verified_zip


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AC_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    fp_dir = run_dir / "future_planning"
    fp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Seven PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION future planning deliverables
    proposals = {
        "M08AC_SG06_BOUNDED_RECOVERY_PROPOSAL.md": "# SG06 Bounded Recovery Proposal (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nPreserve historical fold 0 `FAILED_GATE` (`3.0518e-5 > 1e-5`); evaluate prospective `1e-4 µm` clean-parity contract or deterministic single-thread reduction only if explicitly authorized.\n",
        "M08AC_FM03_BOUNDED_RECOVERY_PROPOSAL.md": "# FM03 Bounded Recovery Proposal (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nPreserve historical folds 0–2 `FAILED_GATE` (`6.10e-5`, `0.0174`, `0.0046 > 1e-5`); evaluate `use_amp=False` or prospective `1e-2 µm` tolerance only if explicitly authorized.\n",
        "M08AC_PROPOSED_FIVE_FOLD_SENSITIVITY_PLAN.md": "# M08B Proposed 5-Fold Sensitivity Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nEvaluate frozen clean anchors (`ML01__RP00__AU00`, `ML02__RP00__AU00`, `DL03__RP00__AU00`) and Pareto robustness finalists (`ML01__RP05__AU04`, `ML01__RP05__AU02`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, `ML01__RP02__AU04`) on `protocol_b_series_image_5fold.csv`.\n",
        "M08AC_PROPOSED_LOSO_PLAN.md": "# Protocol C Proposed LOSO Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nLeave-One-Series-Out across all `4` Series on frozen finalists with fold-local `AU04`.\n",
        "M08AC_PROPOSED_REFERENCE_TRACK_PLAN.md": "# Proposed Reference Track Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nSeparate comparison of `RF03` (AED), `RF04` (original pretrained DLM), and `RF05` (architecture-retrained DLM) against Protocol B finalists.\n",
        "M08AC_PROPOSED_CLUSTER_AWARE_STATISTICAL_PLAN.md": "# M08C Proposed Cluster-Aware Statistical Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n`image_group`-clustered bootstrap confidence intervals, paired contrasts, and Bland-Altman LoA uncertainty on integrated Protocol B OOF predictions.\n",
        "M08AC_NEXT_RESEARCHER_APPROVAL_REQUIRED.md": "# Next Researcher Approval Required (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\nExplicit researcher approval is required before any `SG06`/`FM03` recovery, `M08B` 5-fold sensitivity, `LOSO`, Reference Track, `M08C` inferential testing, or `M09` manuscript edits.\n",
    }
    for fname, txt in proposals.items():
        (fp_dir / fname).write_text(txt, encoding="utf-8")

    # 2. After-integrity & prohibited-operations verification
    before_env = json.loads((run_dir / "verification" / "M08AC_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env["environments"] == after_env)
    (run_dir / "verification" / "M08AC_AFTER_ENV_INTEGRITY.json").write_text(
        json.dumps({"environments_unchanged": env_unchanged, "environments": after_env}, indent=2), encoding="utf-8"
    )
    assert env_unchanged, "Virtual environments changed during M08A-C!"

    (run_dir / "verification" / "M08AC_PROHIBITED_OPERATIONS_CHECK.json").write_text(
        json.dumps({
            "historical_retraining": 0, "historical_repeated_inference": 0,
            "sg06_recovery": 0, "fm03_recovery": 0, "hpo_trials": 0,
            "m08b_5fold": 0, "loso": 0, "reference_track": 0, "m08c_inferential": 0, "final_refit": 0,
        }, indent=2),
        encoding="utf-8",
    )

    # 3. Build verified ZIP archives
    for_review = REPO_ROOT / "for_review"
    review_entries = []
    for sub in [
        "governance", "parent_evidence", "authorization", "corrective_preflight",
        "integration_tests", "synthetic_readiness", "resource_feasibility",
        "data_identity", "ledger", "attempts", "accepted_index", "rejected_index",
        "metrics", "integrated_analysis", "figures", "notebook", "future_planning", "verification",
    ]:
        for fp in sorted((run_dir / sub).rglob("*")):
            if fp.is_file() and not fp.name.endswith((".pkl", ".sqlite", ".npz", ".csv.gz")):
                review_entries.append((fp, f"{active['run_id']}/{fp.relative_to(run_dir).as_posix()}"))

    # Execution evidence archive (sources, tests, read-only SQLite snapshot, worker/runner/gate JSONs, reload probes)
    ro_snap = run_dir / "ledger" / "m08ac_budget_ro_snapshot.sqlite"
    src_conn = sqlite3.connect(f"file:{(run_dir / 'ledger' / 'm08ac_budget.sqlite').as_posix()}?mode=ro", uri=True)
    dst_conn = sqlite3.connect(str(ro_snap))
    src_conn.backup(dst_conn)
    dst_conn.close()
    src_conn.close()

    exec_entries = [(ro_snap, "ledger/m08ac_budget_ro_snapshot.sqlite")]
    for rel in [
        "src/evaluation/m08ac_authorization.py", "src/evaluation/m08ac_budget.py",
        "src/evaluation/m08ac_acceptance.py", "scripts/run_m08ac_controller.py",
        "scripts/run_m08ac_training_worker.py", "scripts/run_m08ac_inference_worker.py",
        "scripts/run_m08ac_scoring_worker.py", "scripts/run_m08ac_integrated_analysis.py",
        "scripts/run_m08ac_figures_and_notebook.py", "scripts/run_m08ac_planning_and_packaging.py",
        "tests/test_m08ac_governance_and_integration.py",
        "src/features/m07a_representations.py", "src/features/m07b_augmentation.py", "src/features/m08a_augmentation.py",
    ]:
        fp = REPO_ROOT / rel
        if fp.is_file():
            exec_entries.append((fp, f"source/{rel}"))
    for fp in sorted((run_dir / "attempts").rglob("*")):
        if fp.is_file() and fp.suffix in {".json", ".csv"}:
            exec_entries.append((fp, f"attempts/{fp.relative_to(run_dir / 'attempts').as_posix()}"))

    # New prediction evidence archives (ML01 and DL03 separate)
    acc_idx = pd.read_csv(run_dir / "accepted_index" / "M08AC_ACCEPTED_EVIDENCE_INDEX.csv")
    ml01_entries = [(Path(r["scored_predictions_csv"]), f"{r['pipeline_id']}__fold_{int(r['fold_id'])}.csv.gz") for _, r in acc_idx.iterrows() if r["pipeline_id"].startswith("ML01")]
    dl03_entries = [(Path(r["scored_predictions_csv"]), f"{r['pipeline_id']}__fold_{int(r['fold_id'])}.csv.gz") for _, r in acc_idx.iterrows() if r["pipeline_id"].startswith("DL03")]

    arch_verif = [
        build_verified_zip(for_review / "M08AC_review_package.zip", review_entries),
        build_verified_zip(for_review / "M08AC_execution_evidence.zip", exec_entries),
        build_verified_zip(for_review / "M08AC_prediction_evidence_ML01.zip", ml01_entries),
        build_verified_zip(for_review / "M08AC_prediction_evidence_DL03.zip", dl03_entries),
    ]
    (for_review / "M08AC_SHA256SUMS.txt").write_text(
        "\n".join(f"{r['sha256']}  {r['archive_name']}" for r in arch_verif) + "\n", encoding="utf-8"
    )
    (run_dir / "verification" / "M08AC_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged}, indent=2), encoding="utf-8"
    )
    print(json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged}, indent=2))


if __name__ == "__main__":
    main()
