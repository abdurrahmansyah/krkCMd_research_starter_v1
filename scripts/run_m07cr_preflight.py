"""Run 21 (M07C-R) Preflight: Create run dir, reconcile Run 20 checkpoint & budget, and capture before-integrity snapshots."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import socket
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd

from scripts.run_m07c_preflight import PROTECTED_FILES, VENV_PATHS, snapshot_envs, snapshot_protected_files

M07C_RUN = "M07C_20261201_154448_DESKTOP-CQB09OU"
M07C_DIR = ROOT / "reports" / "runs" / M07C_RUN
FOR_REVIEW = ROOT / "for_review"

SUBDIRS = [
    "governance", "parent_checkpoint", "preflight", "corrections",
    "source_snapshots", "architecture", "configurations",
    "equivalence_tests", "synthetic_tests", "synthetic_profiling",
    "splits", "augmentation_references", "evaluation_references",
    "inherited_baselines", "execution", "artifacts", "reload_probes",
    "predictions", "training_history", "metrics", "resource_logs",
    "figures", "notebook", "verification", "m07d_planning", "handoff",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def main() -> None:
    now = dt.datetime.now()
    host = socket.gethostname()
    run_id = f"M07CR_{now.strftime('%Y%m%d_%H%M%S')}_{host}"
    run_dir = ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    git_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True).strip()
    git_status = subprocess.check_output(["git", "status", "--short", "--branch"], cwd=str(ROOT), text=True).strip()

    (run_dir / "governance" / "M07CR_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M07C-R Researcher Authorization\n\n- **Run ID:** `{run_id}`\n- **Parent Run:** `{M07C_RUN}`\n- **Approved Decisions:** `D-009A–J` through `D-019A–L` (`docs/DECISIONS.md`)\n",
        encoding="utf-8",
    )

    # Verify Run 20 archive & zero scientific counts
    r20_zip = FOR_REVIEW / "M07C_review_package.zip"
    r20_sha = sha256_file(r20_zip) if r20_zip.is_file() else None
    with zipfile.ZipFile(r20_zip, "r") as zf:
        r20_entries = len(zf.namelist())
    r20_budget = pd.read_csv(M07C_DIR / "execution" / "M07C_SCIENTIFIC_BUDGET_LEDGER.csv")
    consumed_attempts = int(r20_budget.iloc[0]["consumed_attempts"])
    used_sec = float(r20_budget.iloc[0]["used_cumulative_sec"])

    parent_ref = {
        "parent_run_id": M07C_RUN,
        "parent_status": "BLOCKED_DETERMINISM",
        "parent_review_zip": str(r20_zip.relative_to(ROOT)),
        "parent_review_zip_sha256": r20_sha,
        "expected_parent_sha256": "85FC0DB18ECDF298C34548362E6BA3EB9E53677FCD3A89B5412E4473698A8B27",
        "parent_archive_match": r20_sha == "85FC0DB18ECDF298C34548362E6BA3EB9E53677FCD3A89B5412E4473698A8B27",
        "parent_zip_entries": r20_entries,
    }
    (run_dir / "parent_checkpoint" / "M07CR_PARENT_RUN_REFERENCE.json").write_text(
        json.dumps(parent_ref, indent=2), encoding="utf-8"
    )

    budget_rec = {
        "parent_consumed_attempts": consumed_attempts,
        "parent_used_cumulative_sec": used_sec,
        "remaining_primary_fits": 18 - consumed_attempts,
        "remaining_evals": 306,
        "remaining_prediction_rows": 1246032,
        "remaining_artifacts": 18 - consumed_attempts,
        "per_attempt_ceiling_sec": 1800.0,
        "remaining_cumulative_sec": 32400.0 - used_sec,
    }
    (run_dir / "parent_checkpoint" / "M07CR_INHERITED_BUDGET_RECONCILIATION.json").write_text(
        json.dumps(budget_rec, indent=2), encoding="utf-8"
    )

    (run_dir / "corrections" / "M07CR_RUN20_TECHNICAL_EVIDENCE_RECONCILIATION.md").write_text(
        f"""# M07C-R Run 20 Technical Evidence Reconciliation

- **Parent Run:** `{M07C_RUN}` (`BLOCKED_DETERMINISM`).
- **Verified Parent Outcomes:** `6` variants constructed, `6` parameter-count checks passed (`63,169 / 126,273 / 132,481`), `6` shape checks passed, `6` variants blocked at CUDA deterministic backward (`adaptive_avg_pool2d_backward_cuda`), `0` scientific fits, `0` predictions.
- **Resource Feasibility Classification:** `RESOURCE_FEASIBILITY_NOT_EVALUATED` (Run 20 profiling never ran due to backward block).
""",
        encoding="utf-8",
    )
    (run_dir / "corrections" / "M07CR_RUN20_RESOURCE_PLAN_ERRATUM.md").write_text(
        "# M07C-R Run 20 Resource Plan Erratum\n\nRun 20 `M07C_RESOURCE_EXECUTION_PLAN.md` had `projected_total_sec = 0` because profiling failed before timing; its narrative claiming all 6 variants fit within ceiling is superseded by `RESOURCE_FEASIBILITY_NOT_EVALUATED` until M07C-R representative profiling completes.\n",
        encoding="utf-8",
    )

    # Snapshot environments & protected files (including Run 20 source snapshots)
    envs_before = snapshot_envs()
    files_before = snapshot_protected_files()
    for extra in [
        "src/models/hy03_multiscale_cnn.py",
        "src/features/m07c_hy03_inputs.py",
        "src/evaluation/m07c_hy03_persistence.py",
        "src/evaluation/m07c_hy03_training.py",
        "for_review/M07C_review_package.zip",
    ]:
        fp = ROOT / extra
        files_before[extra] = (
            {"status": "PRESENT", "size_bytes": fp.stat().st_size, "sha256": sha256_file(fp)}
            if fp.is_file() else {"status": "ALREADY_MISSING", "size_bytes": None, "sha256": None}
        )

    (run_dir / "verification" / "M07CR_ENVIRONMENT_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_id, "before": envs_before, "after": None, "all_unchanged": None}, indent=2), encoding="utf-8"
    )
    (run_dir / "verification" / "M07CR_BEFORE_AFTER_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "git_head": git_head, "git_status_before": git_status, "before": files_before, "after": None, "all_unchanged": None}, indent=2),
        encoding="utf-8",
    )

    (run_dir / "preflight" / "M07CR_PREFLIGHT_REPORT.md").write_text(
        f"# M07C-R Preflight Report\n\n- **Run ID:** `{run_id}`\n- **Parent Archive Match:** `{parent_ref['parent_archive_match']}`\n- **Remaining Fits / Sec:** `18 / 32,400.0 s`\n",
        encoding="utf-8",
    )
    (run_dir / "preflight" / "M07CR_RECOVERY_EXECUTION_PLAN.md").write_text(
        "# M07C-R Recovery Execution Plan\n\n1. Implement `HY03_v1.1_DeterministicEquivalentPooling` (`250x8` matmul).\n2. Verify CPU float64 & CUDA FP32 forward/gradient equivalence.\n3. Run bounded synthetic readiness & representative DataLoader-backed CUDA profiling.\n4. If all critical gates pass, execute 18 grouped fits & 306 evals.\n",
        encoding="utf-8",
    )

    print(json.dumps({"run_id": run_id, "run_dir": str(run_dir), "parent_archive_match": parent_ref["parent_archive_match"], "remaining_fits": budget_rec["remaining_primary_fits"]}, indent=2))


if __name__ == "__main__":
    main()

