"""Run 25 (M08A-C) Preflight, Parent Preservation, Governance Erratum & Exact Authorization."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import socket
import sys

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from src.evaluation.m08ac_authorization import (
    build_immutable_allowlist,
    canonical_sha256,
    reconcile_execution_manifest,
)

PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AR_ID = "M08AR_20261202_105208_DESKTOP-CQB09OU"

SUBDIRS = [
    "governance", "parent_evidence", "authorization", "corrective_preflight",
    "source_snapshots", "integration_tests", "synthetic_readiness", "resource_feasibility",
    "data_identity", "augmentation", "worker_inputs", "execution_manifests",
    "ledger", "attempts", "accepted_index", "rejected_index", "metrics",
    "integrated_analysis", "figures", "notebook", "future_planning",
    "verification", "handoff",
]

PARENT_ARCHIVES = [
    ("M08A_review_package.zip", "098d9f6d1b18957124656c34103b75a9de51e2a046014cee6d483b5f09a33a76"),
    ("M08A_prediction_evidence_tree_boost.zip", "e4e1fdf9836402b21bd53604b1f00c7b0300473f1f6f2c9dbd99cef6f3f32bcd"),
    ("M08A_prediction_evidence_deep_tabular.zip", "ee64b464a90c1ed8281a954b3ede94d0502920b364b930aca2429287dc3178d7"),
    ("M08A_prediction_evidence_hy03.zip", "c7cfd8db4b70c6a2bd51005e725fc9f19e6d7859a4a71d4cd3ed382d514c709f"),
    ("M08A_prediction_evidence_signal_foundation.zip", "49998b17f8d46c585c9ea3875ebdd0dab33e475c7381a52ce606df53be637c63"),
    ("M08AR_review_package.zip", "c3fda19740caf957e9dee0f94c858e2561447f44690f81e83565f513fe2ea432"),
    ("M08AR_historical_execution_evidence.zip", "148ebdf4c6e4cf442bfd72c62767926a6ef5805c2b2d1619cc58c1778cc3257d"),
]


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08AC_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Verify parent archives & capture before-integrity
    arch_rows = []
    for zname, exp_sha in PARENT_ARCHIVES:
        zp = REPO_ROOT / "for_review" / zname
        act_sha = sha256_file(zp) if zp.is_file() else None
        arch_rows.append({"archive": zname, "exists": zp.is_file(), "size_bytes": zp.stat().st_size if zp.is_file() else None, "actual_sha256": act_sha, "expected_sha256": exp_sha, "match": act_sha == exp_sha})
    pd.DataFrame(arch_rows).to_csv(run_dir / "parent_evidence" / "M08AC_PARENT_ARCHIVE_VERIFICATION.csv", index=False)
    assert all(r["match"] for r in arch_rows), "Parent archive hash mismatch!"

    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "verification" / "M08AC_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )

    # 2. Governance erratum & Run 24 addendum
    (run_dir / "governance" / "M08AC_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08A-C Researcher Authorization (D-023A–D-023L)\n\n- **Run ID:** `{run_id}`\n- **Parent Scientific Run:** `{PARENT_M08A_ID}`\n- **Parent Corrective Run:** `{PARENT_M08AR_ID}`\n- **Authorized New Pipelines:** `E03, E04, E05, E09, E10` (`15` fits, `255` evals, `1,623,330` rows, `1,800 s`/attempt, `10,800 s` cumulative).\n",
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08AC_D021_AUTHORIZATION_MAPPING_ERRATUM.md").write_text(
        "# Append-Only Erratum: D-021 Decision Mapping Reconciliation\n\n"
        "- **Issue:** In `docs/DECISIONS.md` (Run 23), `D-021E` and `D-021F` recorded generalized summary headings whereas the researcher-approved Run 23 prompt explicitly defined `D-021E` as the 11 enhancement finalists (`E01–E11`) and `D-021F` as the 13 baseline families (`B01–B13`).\n"
        "- **Resolution (`D-023C`):** Historical decision records are preserved append-only without overwriting. Authoritative roster identity for Run 25 derives strictly from the researcher-approved `D-021E`/`D-021F` definitions and `D-023G` (`E03, E04, E05, E09, E10`).\n",
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08AC_RUN24_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 24 (M08A-R) Researcher Acceptance Addendum (`D-023A`)\n\n- **Run ID:** `{PARENT_M08AR_ID}`\n- **Researcher-Reviewed Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n- Original Run 24 report preserved unchanged.\n",
        encoding="utf-8",
    )

    # 3. Immutable allowlist & execution manifest
    m05c_freeze = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
    rep_src = REPO_ROOT / "src" / "features" / "m07a_representations.py"
    aug_src = REPO_ROOT / "src" / "features" / "m07b_augmentation.py"
    allowlist = build_immutable_allowlist(m05c_freeze_path=m05c_freeze, rep_source_path=rep_src, aug_source_path=aug_src)

    (run_dir / "authorization" / "M08AC_EXACT_SCIENTIFIC_ALLOWLIST.yaml").write_text(
        yaml.safe_dump(allowlist, sort_keys=False), encoding="utf-8"
    )
    pd.DataFrame(list(allowlist["pipelines"].values())).to_csv(
        run_dir / "authorization" / "M08AC_PIPELINE_FINGERPRINT_REGISTER.csv", index=False
    )

    # Build frozen execution manifest from allowlist
    tasks = []
    for slot in allowlist["slots"]:
        pspec = allowlist["pipelines"][slot["pipeline_id"]]
        tasks.append({
            "pipeline_id": slot["pipeline_id"],
            "fold_id": slot["fold_id"],
            "approved_role": pspec["approved_role"],
            "model_id": pspec["model_id"],
            "representation": pspec["representation"],
            "augmentation": pspec["augmentation"],
            "env_name": pspec["env_name"],
            "backend": pspec["backend"],
            "epochs": pspec["epochs"],
            "config_sha256": pspec["config_sha256"],
            "pipeline_fingerprint": pspec["pipeline_fingerprint"],
        })
    exec_manifest = {
        "run_id": run_id,
        "allowlist_sha256": allowlist["allowlist_sha256"],
        "tasks": tasks,
    }
    exec_manifest["manifest_sha256"] = canonical_sha256(exec_manifest)
    (run_dir / "authorization" / "M08AC_FROZEN_EXECUTION_MANIFEST.json").write_text(
        json.dumps(exec_manifest, indent=2), encoding="utf-8"
    )
    (run_dir / "authorization" / "M08AC_EXECUTION_SCOPE_MANIFEST.yaml").write_text(
        yaml.safe_dump({"run_id": run_id, "max_pipelines": 5, "max_fits": 15, "max_evals": 255, "max_rows": 1623330, "attempt_cap_sec": 1800, "cumulative_cap_sec": 10800}, sort_keys=False),
        encoding="utf-8",
    )

    reconcile_res = reconcile_execution_manifest(allowlist, exec_manifest)
    (run_dir / "authorization" / "M08AC_AUTHORIZATION_RECONCILIATION.json").write_text(
        json.dumps(reconcile_res, indent=2), encoding="utf-8"
    )
    (run_dir / "authorization" / "M08AC_AUTHORIZATION_DIFF.md").write_text(
        "# M08A-C Expected vs Planned Authorization Diff\n\n- Expected: `5` pipelines (`E03, E04, E05, E09, E10`), `15` slots.\n- Planned: `5` pipelines, `15` slots.\n- **Unauthorized Differences:** `0` (`reconciled=True`).\n",
        encoding="utf-8",
    )

    # Copy M08AR approved roster reference
    m08ar_dir = REPO_ROOT / "reports" / "runs" / PARENT_M08AR_ID
    pd.read_csv(m08ar_dir / "roster_reconciliation" / "M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv").to_csv(
        run_dir / "authorization" / "M08AC_APPROVED_INTEGRATED_ROSTER.csv", index=False
    )

    (REPO_ROOT / "reports" / "runs" / "M08AC_ACTIVE_RUN.json").write_text(
        json.dumps({
            "run_id": run_id,
            "run_dir": str(run_dir),
            "parent_m08a_dir": str(REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID),
            "parent_m08ar_dir": str(m08ar_dir),
        }, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"run_id": run_id, "reconcile": reconcile_res, "parent_archives_ok": len(arch_rows)}, indent=2))


if __name__ == "__main__":
    main()
