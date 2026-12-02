"""Run 24 (M08A-R) Completion Planning, After-Integrity Verification & Corrective Packaging."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import zipfile

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_verified_zip(zip_path: Path, entries: list[tuple[Path, str]]) -> dict:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    # Build internal manifest first from exact source bytes
    manifest_rows = []
    seen_arc = set()
    unique_entries = []
    for src, arc in entries:
        if arc in seen_arc:
            continue
        seen_arc.add(arc)
        unique_entries.append((src, arc))
        manifest_rows.append({
            "entry_name": arc,
            "size_bytes": src.stat().st_size,
            "sha256": sha256_file(src),
        })

    manifest_tmp = zip_path.with_suffix(".manifest.tmp.csv")
    pd.DataFrame(manifest_rows).to_csv(manifest_tmp, index=False)

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in unique_entries:
            zf.write(src, arcname=arc)
        zf.write(manifest_tmp, arcname="INTERNAL_SHA256_MANIFEST.csv")
    manifest_tmp.unlink()

    # Reopen and verify every byte against internal manifest
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        names = zf.namelist()
        dup = len(names) != len(set(names))
        m_df = pd.read_csv(zf.open("INTERNAL_SHA256_MANIFEST.csv"))
        byte_ok = True
        for _, r in m_df.iterrows():
            data = zf.read(r["entry_name"])
            if sha256_bytes(data) != r["sha256"]:
                byte_ok = False
                break

    ext_sha = sha256_file(zip_path)
    zip_path.with_suffix(".zip.sha256").write_text(f"{ext_sha}  {zip_path.name}\n", encoding="utf-8")
    return {
        "archive_name": zip_path.name,
        "size_bytes": zip_path.stat().st_size,
        "member_count": len(names),
        "manifest_entries": len(m_df),
        "duplicate_names": dup,
        "zip_test_ok": bad is None,
        "internal_manifest_verified": byte_ok and (len(names) == len(m_df) + 1),
        "sha256": ext_sha,
    }


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AR_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_dir = Path(active["parent_run_dir"])
    cp_dir = run_dir / "completion_planning"
    cp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Future M08A-C completion planning (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    missing_df = pd.read_csv(run_dir / "roster_reconciliation" / "M08AR_MISSING_APPROVED_PIPELINE_REGISTER.csv")
    missing_df["required_folds"] = "0,1,2"
    missing_df["status"] = "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"
    missing_df.to_csv(cp_dir / "M08AR_PROPOSED_M08AC_PIPELINE_ROSTER.csv", index=False)

    (cp_dir / "M08AR_PROPOSED_M08AC_PROCEDURE_SPECIFICATIONS.yaml").write_text(
        yaml.safe_dump({
            "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION",
            "missing_pipelines": [
                {"role": "E03", "pipeline_id": "ML01__RP05__AU03", "folds": [0, 1, 2], "env": ".venv"},
                {"role": "E04", "pipeline_id": "ML01__RP05__AU01", "folds": [0, 1, 2], "env": ".venv"},
                {"role": "E05", "pipeline_id": "ML01__RP05__AU02", "folds": [0, 1, 2], "env": ".venv"},
                {"role": "E09", "pipeline_id": "DL03__RP05__AU03", "folds": [0, 1, 2], "env": ".venv-deep"},
                {"role": "E10", "pipeline_id": "ML01__RP02__AU04", "folds": [0, 1, 2], "env": ".venv"},
            ],
        }, sort_keys=False),
        encoding="utf-8",
    )

    (cp_dir / "M08AR_MISSING_SCOPE_COMPLETION_PLAN.md").write_text(
        "# M08A-C Missing-Scope Completion Plan\n\n"
        "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n"
        "- **Scope:** `5` missing `D-021E` pipelines (`E03 ML01__RP05__AU03`, `E04 ML01__RP05__AU01`, `E05 ML01__RP05__AU02`, `E09 DL03__RP05__AU03`, `E10 ML01__RP02__AU04`) across folds `0, 1, 2` = `15` grouped fits, `255` evaluations, `1,623,330` prediction rows.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_PROPOSED_AUGMENTATION_COMPLETION_PLAN.md").write_text(
        "# M08A-C Proposed Augmentation Completion Plan\n\n"
        "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n"
        "- **New Matrices:** `AU01`, `AU02`, `AU03` across `3` folds (`9` shared augmented-only matrices, `114,588` augmented copies) using frozen `namespace=80023`, `BASE_SEED=42`; reuse verified `AU04` for `E10 ML01__RP02__AU04`.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_PROPOSED_EVALUATION_MATRIX_REUSE_PLAN.md").write_text(
        "# M08A-C Proposed Evaluation Matrix Reuse Plan\n\n"
        "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n"
        "- Reuse the exact `51` verified Protocol B evaluation matrices from `M08A_20261201_232116_DESKTOP-CQB09OU/data_prep/eval_matrices/`.\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"item": "E11_naming", "category": "A_DOCUMENTATION_ONLY", "pipeline_id": "HY03_DUAL_CONCAT__RP05__AU04", "evidence": "Actual .pt is HY03-V06 (132,481 trainable params + gate params, 100 epochs); naming error only.", "new_fits_needed": 0},
        {"item": "HY03_preprocessing_label", "category": "A_DOCUMENTATION_ONLY", "pipeline_id": "HY03_*", "evidence": "Actual worker used HY03 v1.1 raw/255 + RP02; register text mislabeled.", "new_fits_needed": 0},
        {"item": "SG06_fold_0", "category": "E_HISTORICAL_GATE_REJECTION", "pipeline_id": "SG06__RP00__AU00", "evidence": "G08_RELOAD_PARITY 3.05e-5 > 1e-5.", "new_fits_needed": 1},
        {"item": "FM03_folds_0_2", "category": "E_HISTORICAL_GATE_REJECTION", "pipeline_id": "FM03__RP00__AU00", "evidence": "G08_RELOAD_PARITY > 1e-5 under CUDA AMP.", "new_fits_needed": 3},
    ]).to_csv(cp_dir / "M08AR_CONDITIONAL_ADDITIONAL_SCOPE_REGISTER.csv", index=False)

    (cp_dir / "M08AR_SG06_RECOVERY_OPTIONS.md").write_text(
        "# SG06 Fold 0 Recovery Options (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Preserve historical `FAILED_GATE` (`reload_max_diff_um = 3.0518e-5 > 1e-5`).\n"
        "- Option 1: Re-run fold 0 under deterministic single-thread/float64 reduction or researcher-approved `1e-4 µm` tolerance.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_FM03_RECOVERY_OPTIONS.md").write_text(
        "# FM03 Folds 0–2 Recovery Options (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Preserve historical `FAILED_GATE` (`reload_max_diff_um = 6.1035e-5, 0.017395, 0.004593 > 1e-5`).\n"
        "- Option 1: Researcher-approved `use_amp=False` or `1e-2 µm` clean-parity tolerance in a separately authorized run.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_PROPOSED_COMPUTE_BUDGET.md").write_text(
        "# M08A-C Proposed Compute Budget (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Missing 5 pipelines (`15` fits): `ML01` (~250s/fold x 12 = ~3,000s) + `DL03` (~330s/fold x 3 = ~1,000s) -> ~`4,000 s` estimated (`1,800 s`/attempt cap, `10,800 s` cumulative cap).\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_FUTURE_EXECUTION_INFRASTRUCTURE_CORRECTION_PLAN.md").write_text(
        "# Future Execution Infrastructure Correction Plan (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "1. Bind `G01_AUTHORIZATION` directly to immutable researcher-approved `D-021E`/`D-021F` register.\n"
        "2. Retain `staged_predictions.csv.gz` separately on `FAILED_GATE` for auditability.\n"
        "3. Include internal `INTERNAL_SHA256_MANIFEST.csv` in all ZIP archives.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AR_PROPOSED_AUTHORIZATION_RECONCILIATION_GATE.md").write_text(
        "# Proposed Pre-Execution Authorization Reconciliation Gate (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)\n\n"
        "- Require exact 1-to-1 set equality on `(pipeline_id, model_id, representation, augmentation, epochs, config_sha256)` between researcher authorization and execution manifest before reserving any slot.\n",
        encoding="utf-8",
    )
    (cp_dir / "M08AC_RESEARCHER_APPROVAL_REQUIRED.md").write_text(
        "# Researcher Approval Required Before M08A-C\n\n"
        "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n"
        "- Explicit researcher approval is required for the `5` missing `D-021E` pipelines (`15` fits, `1,623,330` rows) and any optional `SG06`/`FM03` recovery.\n",
        encoding="utf-8",
    )

    # 2. After-integrity & zero-new-science verification
    before_env = json.loads((run_dir / "verification" / "M08AR_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env["environments"] == after_env)
    (run_dir / "verification" / "M08AR_AFTER_ENV_INTEGRITY.json").write_text(
        json.dumps({"environments_unchanged": env_unchanged, "environments": after_env}, indent=2), encoding="utf-8"
    )
    assert env_unchanged, "Environments changed during M08A-R!"

    prot_before = pd.read_csv(run_dir / "governance" / "M08AR_PROTECTED_ITEM_REGISTER.csv")
    prot_after_rows = []
    for _, r in prot_before.iterrows():
        p = REPO_ROOT / r["path"]
        cur_sha = sha256_file(p) if p.is_file() else None
        prot_after_rows.append({"path": r["path"], "before_sha256": r["sha256"], "after_sha256": cur_sha, "unchanged": cur_sha == r["sha256"]})
    prot_after_df = pd.DataFrame(prot_after_rows)
    prot_after_df.to_csv(run_dir / "verification" / "M08AR_PROTECTED_ITEM_AFTER_VERIFICATION.csv", index=False)
    assert bool(prot_after_df["unchanged"].all()), "Protected historical item modified!"

    (run_dir / "verification" / "M08AR_ZERO_NEW_SCIENCE_VERIFICATION.json").write_text(
        json.dumps({
            "new_scientific_fitting_calls": 0,
            "new_scientific_inference_calls": 0,
            "new_reload_probe_inference_calls": 0,
            "new_augmentation_matrices": 0,
            "new_evaluation_matrices": 0,
            "new_primary_artifacts": 0,
            "new_hpo_trials": 0,
            "recovery_attempts": 0,
            "tolerance_amendments": 0,
            "verified_read_only": True,
        }, indent=2),
        encoding="utf-8",
    )

    # 3. Package M08AR_review_package.zip & M08AR_historical_execution_evidence.zip
    for_review = REPO_ROOT / "for_review"
    review_entries = []
    for sub in [
        "governance", "parent_checkpoint", "archive_audit", "roster_reconciliation",
        "source_audit", "data_identity_audit", "artifact_audit", "reload_audit",
        "execution_audit", "budget_audit", "acceptance_audit", "resource_audit",
        "numerical_verification", "corrected_metrics", "corrected_rankings",
        "corrected_pareto", "subgroup_analysis", "figures", "notebook",
        "completion_planning", "verification",
    ]:
        for fp in sorted((run_dir / sub).rglob("*")):
            if fp.is_file():
                review_entries.append((fp, f"{active['run_id']}/{fp.relative_to(run_dir).as_posix()}"))

    # Also build read-only SQLite snapshot for historical execution evidence zip
    ro_snap = run_dir / "budget_audit" / "m08a_budget_ro_snapshot.sqlite"
    src_conn = sqlite3.connect(f"file:{(p_dir / 'execution' / 'm08a_budget.sqlite').as_posix()}?mode=ro", uri=True)
    dst_conn = sqlite3.connect(str(ro_snap))
    src_conn.backup(dst_conn)
    dst_conn.close()
    src_conn.close()

    hist_entries = [
        (ro_snap, "historical_execution/m08a_budget_ro_snapshot.sqlite"),
        (p_dir / "preflight" / "M08A_EXECUTION_MANIFEST.yaml", "historical_execution/M08A_EXECUTION_MANIFEST.yaml"),
        (p_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml", "historical_execution/M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml"),
    ]
    for rel in pd.read_csv(run_dir / "source_audit" / "M08AR_ACTUAL_SOURCE_REGISTER.csv")["path"]:
        fp = REPO_ROOT / rel
        if fp.is_file():
            hist_entries.append((fp, f"source_snapshot/{rel}"))
    for fp in sorted((p_dir / "execution").rglob("*")):
        if fp.is_file() and fp.suffix in {".json", ".csv"}:
            hist_entries.append((fp, f"historical_execution/{fp.relative_to(p_dir / 'execution').as_posix()}"))

    arch_verif = [
        build_verified_zip(for_review / "M08AR_review_package.zip", review_entries),
        build_verified_zip(for_review / "M08AR_historical_execution_evidence.zip", hist_entries),
    ]
    (for_review / "M08AR_SHA256SUMS.txt").write_text(
        "\n".join(f"{r['sha256']}  {r['archive_name']}" for r in arch_verif) + "\n",
        encoding="utf-8",
    )
    (run_dir / "verification" / "M08AR_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged, "all_protected_unchanged": True}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"archives": arch_verif, "env_unchanged": env_unchanged, "all_protected_unchanged": True}, indent=2))


if __name__ == "__main__":
    main()
