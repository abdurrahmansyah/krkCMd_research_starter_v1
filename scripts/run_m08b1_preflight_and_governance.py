"""Run 28 (M08B1) Stage A: Governance, Parent Archive Verification, Errata & Run 27 Source Recovery."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil
import socket
import sys
import zipfile

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

PARENT_M08AFR_ID = "M08AFR_20261202_150110_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"
PARENT_M08AR_ID = "M08AR_20261202_105208_DESKTOP-CQB09OU"
PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"

RUN27_ARCHIVES = [
    ("M08AFR_review_package.zip", 52, "5ae6f0fe61840b6fa894783039b35c799957d307556e1f7f71097cc44510c574"),
    ("M08AFR_execution_evidence.zip", 62, "c6b29ff5a0f88d1d93827ea13e1ae9568542187eaf0e59842f86d59cdb9fe9cf"),
    ("M08AFR_prediction_evidence_SG06.zip", 2, "3bc6e543395130259c2122e0d91b8f6edee3ac9715493d6cb2bff2b718b488e6"),
    ("M08AFR_prediction_evidence_FM03.zip", 4, "3daeb05282ce686e604e81897316e3efdf5fe2c719d3dc2a6df8d5da829ac48a"),
    ("M08AFR_numerical_probe_evidence.zip", 14, "843d4ae43e9a26806a9cfba0dda8f3c3cb5d3193a561cf3a70549c70e9233931"),
]

RUN25_ARCHIVES = [
    ("M08AC_prediction_evidence_ML01.zip", 13, "52cd80468ae4ad271255c6fda9cc3f6e9e310818906f7ec38fe1322ef81c62c4"),
    ("M08AC_prediction_evidence_DL03.zip", 4, "d226579f78e815996ae759ee480c07cc5e677967f366e7816aaa795105b9f371"),
]

SUBDIRS = [
    "governance",
    "parent_evidence",
    "historical_corrective_audit",
    "source_snapshots",
    "controller",
    "integration_tests",
    "authorization",
    "frozen_configurations",
    "split_verification",
    "evaluation_repartition",
    "augmentation",
    "authorized_inputs",
    "numerical_contracts",
    "probes",
    "feasibility",
    "persistent_ledger",
    "attempts",
    "fitted_artifacts",
    "context_evidence",
    "predictions",
    "rejected_evidence",
    "resource_evidence",
    "independent_verification",
    "scientific_analysis",
    "sensitivity_analysis",
    "figures",
    "notebook",
    "future_planning",
    "handoff",
]


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _verify_zip_deep(specs: list[tuple[str, int, str]]) -> list[dict]:
    rows = []
    for zname, exp_cnt, exp_sha in specs:
        zp = REPO_ROOT / "for_review" / zname
        exists = zp.is_file()
        act_sha = sha256_file(zp) if exists else None
        entry_cnt = None
        internal_cnt = None
        internal_ok = False
        zip_test_ok = False
        if exists:
            with zipfile.ZipFile(zp, "r") as zf:
                bad = zf.testzip()
                zip_test_ok = bad is None
                names = zf.namelist()
                entry_cnt = len(names)
                if "INTERNAL_SHA256_MANIFEST.csv" in names:
                    mdf = pd.read_csv(zf.open("INTERNAL_SHA256_MANIFEST.csv"))
                    internal_cnt = len(mdf)
                    internal_ok = all(_sha256_bytes(zf.read(r["entry_name"])) == r["sha256"] for _, r in mdf.iterrows())
        rows.append(
            {
                "archive": zname,
                "exists": exists,
                "size_bytes": zp.stat().st_size if exists else None,
                "expected_entries": exp_cnt,
                "actual_entries": entry_cnt,
                "internal_manifest_entries": internal_cnt,
                "internal_bytes_verified": internal_ok,
                "zip_test_ok": zip_test_ok,
                "expected_sha256": exp_sha,
                "actual_sha256": act_sha,
                "match": bool(exists and act_sha == exp_sha and entry_cnt == exp_cnt and internal_ok and zip_test_ok),
            }
        )
    return rows


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08B1_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Verify Run 27 & Run 25 archives
    r27_rows = _verify_zip_deep(RUN27_ARCHIVES)
    r25_rows = _verify_zip_deep(RUN25_ARCHIVES)
    assert all(r["match"] for r in r27_rows), f"Run 27 archive mismatch: {r27_rows}"
    assert all(r["match"] for r in r25_rows), f"Run 25 archive mismatch: {r25_rows}"
    total_r27_entries = sum(r["actual_entries"] for r in r27_rows)
    total_r27_manifest = sum(r["internal_manifest_entries"] for r in r27_rows)
    assert total_r27_entries == 134, f"Expected 134 Run 27 entries, got {total_r27_entries}"
    assert total_r27_manifest == 129, f"Expected 129 Run 27 manifest entries, got {total_r27_manifest}"

    (run_dir / "parent_evidence" / "M08B1_PARENT_ARCHIVE_VERIFICATION.json").write_text(
        json.dumps(
            {
                "run_id": run_id,
                "run27_total_entries": total_r27_entries,
                "run27_internal_checksum_entries": total_r27_manifest,
                "run27_archives": r27_rows,
                "run25_prediction_archives": r25_rows,
                "all_verified": True,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # 2. Before-env integrity & historical protection baseline
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "resource_evidence" / "M08B1_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )

    protected_paths = [
        REPO_ROOT / "data" / "raw" / "krkCMd_table.csv",
        REPO_ROOT / "configs" / "model_registry.yaml",
        REPO_ROOT / "src" / "features" / "m07a_representations.py",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv",
        REPO_ROOT / "reports" / "runs" / PARENT_M08AFR_ID / "recovery_ledger" / "m08afr_recovery.sqlite",
    ]
    prot_rows = [
        {"path": str(p), "exists": p.is_file(), "size_bytes": p.stat().st_size if p.is_file() else None, "sha256": sha256_file(p) if p.is_file() else None}
        for p in protected_paths
    ]
    (run_dir / "historical_corrective_audit" / "M08B1_HISTORICAL_PROTECTION_BASELINE.json").write_text(
        json.dumps({"run_id": run_id, "protected_files": prot_rows}, indent=2), encoding="utf-8"
    )

    # 3. Governance deliverables
    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    d026_start = dec_txt.find("## D-026A")
    assert d026_start != -1, "D-026A missing from docs/DECISIONS.md"
    (run_dir / "governance" / "M08B1_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08B1 Researcher Authorization (`D-026A`–`D-026L`)\n\n- **Run ID:** `{run_id}`\n\n" + dec_txt[d026_start:],
        encoding="utf-8",
    )

    (run_dir / "governance" / "M08B1_RUN27_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 27 (`M08A-FR`) Researcher Acceptance Addendum (`D-026A`, `D-026B`)\n\n"
        f"- **Parent Run ID:** `{PARENT_M08AFR_ID}`\n"
        "- **Original Agent-Reported Status (Preserved):** `COMPLETE_FULL_APPROVED_PROTOCOL_B_CLOSURE`\n"
        "- **Researcher-Reviewed Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Scope:** `4` accepted recovery slots, `68` condition evaluations, `430,848` independently verified new predictions; `22/22` complete approved pipeline definitions (`13/13` Track I, `11/11` Track II), `7,142,652` integrated approved predictions, `6`-member Pareto Frontier C.\n"
        "- **Historical G08 Failures:** Preserved unchanged. Entire `M08A` recovery cycle is now CLOSED.\n",
        encoding="utf-8",
    )

    d025_start = dec_txt.find("## D-025A")
    d025_end = dec_txt.find("## D-025 Mapping Erratum")
    recorded_d025 = dec_txt[d025_start:d025_end].strip() if (d025_start != -1 and d025_end != -1) else "NOT_FOUND"
    (run_dir / "governance" / "M08B1_D025_EXACT_AUTHORIZATION_SNAPSHOT.md").write_text(
        "# D-025 Recorded Authorization Snapshot\n\n"
        "- **Provenance Note:** The original verbatim Run 27 prompt text is not stored as a separate file on the workstation; below is the exact preserved `D-025A`–`D-025L` text recorded in `docs/DECISIONS.md`.\n\n"
        + recorded_d025
        + "\n",
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08B1_D025_AUTHORIZATION_MAPPING_ERRATUM.md").write_text(
        "# D-025 Governance & Authorization Mapping Erratum (`D-026D`)\n\n"
        "1. **Historical Preservation:** Existing `D-025A`–`D-025L` entries in `docs/DECISIONS.md` are preserved untouched.\n"
        "2. **Discrepancy Identified:** Recorded `D-025A`–`D-025L` entries in `docs/DECISIONS.md` were condensed agent summaries rather than verbatim researcher authorization text, and original researcher prompt-level `D-025` numbering/wording is not separately archived on disk.\n"
        "3. **Authority Rule:** Generated historical decision summaries or renumbering do not supersede explicit researcher authorization.\n",
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08B1_RUN26_FMD06_INTERPRETATION_ERRATUM.md").write_text(
        "# Run 26 (`M08A-F`) `FM-D06` Historical Failure Erratum (`D-026D`)\n\n"
        "- **Correction:** `FM-D06` was an **authorized** Run 26 synthetic AMP-disabled diagnostic.\n"
        "- **Actual Recorded Failure:** `GPU_VRAM_BUDGET_EXCEEDED` (~`22,678.0 MiB` vs `19,545.8 MiB` watchdog allowance), not an unauthorized diagnostic and not an established CUDA OOM exception.\n"
        "- **Distinction:** Authorized Run 26 synthetic AMP-disabled diagnostic vs prohibited Run 27/Run 28 scientific AMP-disabled execution.\n",
        encoding="utf-8",
    )

    lim_rows = [
        {"limitation_id": "R27-L01", "description": "Actual executable Python source was missing from uploaded Run 27 execution archive."},
        {"limitation_id": "R27-L02", "description": "Actual integration-test source was missing from uploaded Run 27 archive."},
        {"limitation_id": "R27-L03", "description": "Saved numerical probe vectors covered cross-load/context comparison but not all same-object repetitions."},
        {"limitation_id": "R27-L04", "description": "G08 continuation handshake recorded PROCEED without complete cryptographic identity linkage."},
        {"limitation_id": "R27-L05", "description": "Uploaded precommit reports did not establish every individual G01-G16 check."},
        {"limitation_id": "R27-L06", "description": "Recorded complete_elapsed_sec equaled precommit_elapsed_sec."},
        {"limitation_id": "R27-L07", "description": "Actual native fitted artifacts, context arrays, and checkpoint bytes were not inspected outside workstation."},
        {"limitation_id": "R27-L08", "description": "Full watchdog evidence was not included in uploaded Run 27 archive."},
        {"limitation_id": "R27-L09", "description": "Notebook 14 primarily displayed existing summaries rather than independent saved-prediction recomputation."},
    ]
    pd.DataFrame(lim_rows).to_csv(run_dir / "historical_corrective_audit" / "M08B1_HISTORICAL_LIMITATIONS_REGISTER.csv", index=False)

    # 4. Read-only Run 27 source recovery
    snap_dir = run_dir / "source_snapshots" / "run27_recovered"
    snap_dir.mkdir(parents=True, exist_ok=True)
    r27_sources = [
        REPO_ROOT / "scripts" / "run_m08afr_controller.py",
        REPO_ROOT / "scripts" / "m08afr_sg06_worker.py",
        REPO_ROOT / "scripts" / "m08afr_fm03_worker.py",
        REPO_ROOT / "scripts" / "m08afr_scoring_worker.py",
        REPO_ROOT / "scripts" / "run_m08afr_integrated_closure.py",
        REPO_ROOT / "src" / "evaluation" / "m08afr_ledger.py",
        REPO_ROOT / "src" / "evaluation" / "m08afr_gates.py",
        REPO_ROOT / "tests" / "test_m08afr_controller_integration.py",
        REPO_ROOT / "scripts" / "resource_policy.py",
    ]
    rec_rows = []
    for sp in r27_sources:
        exists = sp.is_file()
        if exists:
            shutil.copy2(sp, snap_dir / sp.name)
        rec_rows.append(
            {
                "source_path": str(sp.relative_to(REPO_ROOT)),
                "exists": exists,
                "sha256": sha256_file(sp) if exists else None,
                "classification": "CURRENT_SOURCE_ONLY" if exists else "HISTORICAL_SOURCE_NOT_AVAILABLE",
            }
        )
    pd.DataFrame(rec_rows).to_csv(run_dir / "historical_corrective_audit" / "M08B1_RUN27_SOURCE_RECOVERY_REGISTER.csv", index=False)
    pd.DataFrame(rec_rows).to_csv(run_dir / "source_snapshots" / "M08B1_SOURCE_PROVENANCE_REGISTER.csv", index=False)
    pd.DataFrame(rec_rows).to_csv(run_dir / "source_snapshots" / "M08B1_SOURCE_DEPENDENCY_REGISTER.csv", index=False)

    (REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    print(f"M08B1 Stage A Complete: {run_id}")
    print(f"Run Dir: {run_dir}")


if __name__ == "__main__":
    main()
