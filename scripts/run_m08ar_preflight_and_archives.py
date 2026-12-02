"""Run 24 (M08A-R) Preflight, Governance Initialization, Protected Item Snapshot & Parent Archive Audit."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import socket
import sys
import zipfile

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

PARENT_RUN_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_RUN_DIR = REPO_ROOT / "reports" / "runs" / PARENT_RUN_ID

EXPECTED_ARCHIVES = [
    ("M08A_review_package.zip", 748362, 44, "098d9f6d1b18957124656c34103b75a9de51e2a046014cee6d483b5f09a33a76"),
    ("M08A_prediction_evidence_tree_boost.zip", 46728171, 30, "e4e1fdf9836402b21bd53604b1f00c7b0300473f1f6f2c9dbd99cef6f3f32bcd"),
    ("M08A_prediction_evidence_deep_tabular.zip", 23712607, 15, "ee64b464a90c1ed8281a954b3ede94d0502920b364b930aca2429287dc3178d7"),
    ("M08A_prediction_evidence_hy03.zip", 21625278, 12, "c7cfd8db4b70c6a2bd51005e725fc9f19e6d7859a4a71d4cd3ed382d514c709f"),
    ("M08A_prediction_evidence_signal_foundation.zip", 7922743, 5, "49998b17f8d46c585c9ea3875ebdd0dab33e475c7381a52ce606df53be637c63"),
]

SUBDIRS = [
    "governance", "parent_checkpoint", "archive_audit", "roster_reconciliation",
    "source_audit", "configuration_audit", "data_identity_audit", "artifact_audit",
    "reload_audit", "execution_audit", "budget_audit", "acceptance_audit",
    "resource_audit", "numerical_verification", "corrected_metrics",
    "corrected_rankings", "corrected_pareto", "subgroup_analysis", "figures",
    "notebook", "completion_planning", "verification", "handoff",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08AR_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Governance & Scope docs
    (run_dir / "governance" / "M08AR_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M08A-R Researcher Authorization (D-022A–D-022L)\n\n"
        "- **Run ID:** `" + run_id + "`\n"
        "- **Parent Run ID:** `" + PARENT_RUN_ID + "`\n"
        "- **Status:** `APPROVED BY RESEARCHER` (`D-022A` through `D-022L`)\n"
        "- **Boundary:** Read-only corrective audit, saved-prediction metric correction, Pareto correction, provenance closure, and `M08A-C` planning only.\n",
        encoding="utf-8",
    )

    parent_refs = {
        "parent_run_id": PARENT_RUN_ID,
        "parent_run_dir": str(PARENT_RUN_DIR),
        "historical_references": {
            "M03": "reports/runs/M03_20261126_132016_DESKTOP-CQB09OU",
            "M04A": "reports/runs/M04A_20261126_145808_DESKTOP-CQB09OU",
            "M05C": "reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU",
            "M07D": "reports/runs/M07D_20261201_210337_DESKTOP-CQB09OU",
            "M08A": str(PARENT_RUN_DIR.relative_to(REPO_ROOT)),
        },
    }
    (run_dir / "parent_checkpoint" / "M08AR_PARENT_RUN_REFERENCES.json").write_text(
        json.dumps(parent_refs, indent=2), encoding="utf-8"
    )

    scope_manifest = {
        "run_id": run_id,
        "milestone": "M08A-R",
        "read_only": True,
        "authorized_new_scientific_fits": 0,
        "authorized_new_scientific_inferences": 0,
        "authorized_new_reload_probes": 0,
        "authorized_new_augmentations": 0,
        "authorized_new_eval_matrices": 0,
        "authorized_tolerance_amendments": 0,
        "authorized_hpo_trials": 0,
        "authorized_recovery_retries": 0,
    }
    (run_dir / "governance" / "M08AR_READ_ONLY_SCOPE_MANIFEST.yaml").write_text(
        yaml.safe_dump(scope_manifest, sort_keys=False), encoding="utf-8"
    )

    (run_dir / "governance" / "M08AR_RUN23_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# Run 23 (M08A) Researcher Acceptance Addendum\n\n"
        "- **Parent Run ID:** `" + PARENT_RUN_ID + "`\n"
        "- **Original Run 23 Report Status (Preserved):** `COMPLETE`\n"
        "- **Researcher-Reviewed Classification (`D-022B`):** `PARTIAL_WITH_PROTOCOL_DEVIATION`\n"
        "- **Numerical Integrity (`D-022A`):** Accepted for `6,711,804` saved prediction rows, exact `MANwidth`, canonical held-out ordering, and nonnegative clipping.\n"
        "- **Protocol Deviations Identified:**\n"
        "  1. Five approved `D-021E` pipelines missing (`ML01__RP05__AU03`, `ML01__RP05__AU01`, `ML01__RP05__AU02`, `DL03__RP05__AU03`, `ML01__RP02__AU04`).\n"
        "  2. Five unauthorized substitute pipelines executed (`ML01__RP02__AU00`, `DL03__RP05__AU00`, `DL03__RP05__AU04`, `HY03_SINGLE_RAW__RP00__AU04`, `HY03_DUAL_CONCAT__RP05__AU04_UM01`).\n"
        "  3. `E11` architecture/naming ambiguity (`HY03_DUAL_CONCAT__RP05__AU04` vs `HY03_DUAL_GATED__AU04` / `HY03-V06`).\n"
        "  4. Primary metric policy confusion (nonnegative metrics reported as primary, changing `HY03` vs `Extra Trees` robustness rank) & unapproved `30 µm` tolerance.\n"
        "  5. Four historical `G08_RELOAD_PARITY` failures (`SG06` fold 0; `FM03` folds 0–2).\n",
        encoding="utf-8",
    )

    # 2. Protected items register & Before-Environment integrity
    protected_paths = [
        REPO_ROOT / "AGENT.md",
        REPO_ROOT / "configs" / "model_registry.yaml",
        REPO_ROOT / "configs" / "baseline.yaml",
        REPO_ROOT / "data" / "raw" / "krkCMd_table.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv",
        REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json",
        REPO_ROOT / "notebooks" / "10_M08A_protocol_b_multi_paradigm_robustness_analysis.ipynb",
        REPO_ROOT / "for_review" / "result_run_23_M08A.md",
        REPO_ROOT / "for_review" / "M08A_PREDICTION_ARCHIVE_INDEX.csv",
        REPO_ROOT / "for_review" / "SHA256SUMS.txt",
        PARENT_RUN_DIR / "execution" / "m08a_budget.sqlite",
    ]
    for zname, _, _, _ in EXPECTED_ARCHIVES:
        protected_paths.append(REPO_ROOT / "for_review" / zname)

    prot_rows = []
    for p in protected_paths:
        prot_rows.append({
            "path": p.relative_to(REPO_ROOT).as_posix(),
            "exists": p.exists(),
            "size_bytes": p.stat().st_size if p.exists() else None,
            "sha256": sha256_file(p) if p.exists() else None,
        })
    pd.DataFrame(prot_rows).to_csv(run_dir / "governance" / "M08AR_PROTECTED_ITEM_REGISTER.csv", index=False)

    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "verification" / "M08AR_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )

    # 3. Parent archive integrity & entry-level SHA-256
    arch_rows = []
    entry_rows = []
    for_review = REPO_ROOT / "for_review"
    ext_shas = {}
    if (for_review / "SHA256SUMS.txt").is_file():
        for ln in (for_review / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
            parts = ln.strip().split()
            if len(parts) >= 2:
                ext_shas[parts[1]] = parts[0]

    for zname, exp_size, exp_entries, exp_sha in EXPECTED_ARCHIVES:
        zp = for_review / zname
        exists = zp.is_file()
        actual_size = zp.stat().st_size if exists else None
        actual_sha = sha256_file(zp) if exists else None
        n_entries = 0
        dup_names = False
        zip_ok = False
        has_internal_manifest = False
        if exists:
            with zipfile.ZipFile(zp, "r") as zf:
                names = zf.namelist()
                n_entries = len(names)
                dup_names = len(names) != len(set(names))
                zip_ok = zf.testzip() is None
                has_internal_manifest = any("MANIFEST" in nm.upper() or "SHA256" in nm.upper() for nm in names)
                for info in zf.infolist():
                    data = zf.read(info.filename)
                    entry_rows.append({
                        "archive_name": zname,
                        "entry_name": info.filename,
                        "uncompressed_bytes": info.file_size,
                        "compressed_bytes": info.compress_size,
                        "entry_sha256": sha256_bytes(data),
                    })
        arch_rows.append({
            "archive_name": zname,
            "exists": exists,
            "actual_size_bytes": actual_size,
            "expected_size_bytes": exp_size,
            "size_match": actual_size == exp_size,
            "actual_sha256": actual_sha,
            "expected_sha256": exp_sha,
            "sha256_match": actual_sha == exp_sha,
            "external_sha256sums_match": ext_shas.get(zname) == actual_sha,
            "actual_entries": n_entries,
            "expected_entries": exp_entries,
            "entries_match": n_entries == exp_entries,
            "duplicate_names": dup_names,
            "zip_test_ok": zip_ok,
            "internal_manifest_present": has_internal_manifest,
        })

    pd.DataFrame(arch_rows).to_csv(run_dir / "archive_audit" / "M08AR_PARENT_ARCHIVE_INTEGRITY.csv", index=False)
    entry_df = pd.DataFrame(entry_rows)
    entry_df.to_csv(run_dir / "archive_audit" / "M08AR_PARENT_ARCHIVE_ENTRY_SHA256.csv", index=False)

    # Reconcile M08A_PREDICTION_ARCHIVE_INDEX.csv against actual archive entries
    idx_df = pd.read_csv(for_review / "M08A_PREDICTION_ARCHIVE_INDEX.csv")
    pred_entries = entry_df.loc[entry_df["entry_name"].str.endswith(".csv.gz")].copy()
    rec_df = idx_df.merge(
        pred_entries,
        left_on=["archive_name", "member_name"],
        right_on=["archive_name", "entry_name"],
        how="outer",
    )
    rec_df["sha256_match"] = rec_df["sha256"] == rec_df["entry_sha256"]
    rec_df.to_csv(run_dir / "archive_audit" / "M08AR_PARENT_PREDICTION_INDEX_RECONCILIATION.csv", index=False)

    (run_dir / "governance" / "M08AR_PREFLIGHT_REPORT.md").write_text(
        f"# M08A-R Preflight Report\n\n- Run ID: `{run_id}`\n- Parent Run ID: `{PARENT_RUN_ID}`\n"
        f"- Parent archives verified: `{sum(1 for r in arch_rows if r['sha256_match'] and r['zip_test_ok'])}/{len(arch_rows)}`\n"
        f"- Prediction archive members reconciled: `{int(rec_df['sha256_match'].sum())}/{len(rec_df)}`\n",
        encoding="utf-8",
    )

    (REPO_ROOT / "reports" / "runs" / "M08AR_ACTIVE_RUN.json").write_text(
        json.dumps({"run_id": run_id, "run_dir": str(run_dir), "parent_run_id": PARENT_RUN_ID, "parent_run_dir": str(PARENT_RUN_DIR)}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({
        "run_id": run_id,
        "archives_ok": sum(1 for r in arch_rows if r["sha256_match"] and r["zip_test_ok"]),
        "pred_members_ok": int(rec_df["sha256_match"].sum()),
        "internal_manifests_present": sum(1 for r in arch_rows if r["internal_manifest_present"]),
    }, indent=2))


if __name__ == "__main__":
    main()
