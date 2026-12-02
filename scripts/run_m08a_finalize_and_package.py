"""Finalize M08A: HY03 Provenance, Future Plans, After-Integrity Verification, and Partitioned Archives."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import sys
import zipfile

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import PROTECTED_FILES, VENV_NAMES, capture_env_snapshot, sha256_file
from src.evaluation.m08a_budget import M08ABudgetLedger
from src.evaluation.m08a_provenance import collect_hy03_inventory


def _zip_files(zip_path: Path, entries: list[tuple[Path, str]]) -> dict:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arcname in entries:
            zf.write(src, arcname=arcname)
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        n_members = len(zf.namelist())
    sha = sha256_file(zip_path)
    zip_path.with_suffix(".zip.sha256").write_text(f"{sha}  {zip_path.name}\n", encoding="utf-8")
    return {
        "archive_name": zip_path.name,
        "size_bytes": zip_path.stat().st_size,
        "member_count": n_members,
        "sha256": sha,
        "zip_test_ok": bad is None,
    }


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])

    # 1. HY03 provenance inventory (executed in .venv-deep which has torch)
    import subprocess
    deep_py = REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe"
    prov_code = (
        "import json, pandas as pd\n"
        "from pathlib import Path\n"
        "from src.evaluation.m08a_provenance import collect_hy03_inventory\n"
        f"run_dir = Path(r'{run_dir}')\n"
        "hy_rows = []\n"
        "for pt in sorted((run_dir / 'artifacts').glob('HY03_*.pt')):\n"
        "    pid, fstr = pt.stem.rsplit('__fold_', 1)\n"
        "    hy_rows.extend(collect_hy03_inventory(pt, pipeline_id=pid, fold_id=int(fstr)))\n"
        "if hy_rows:\n"
        "    pd.DataFrame(hy_rows).to_csv(run_dir / 'artifacts' / 'M08A_HY03_STATE_PROVENANCE.csv', index=False)\n"
    )
    subprocess.run([str(deep_py), "-c", prov_code], cwd=REPO_ROOT, check=True)

    # 2. Export SQLite ledger snapshot
    ledger = M08ABudgetLedger(run_dir / "execution" / "m08a_budget.sqlite", require_existing=True)
    ledger.export_dataframe().to_csv(run_dir / "execution" / "M08A_BUDGET_LEDGER_EXPORT.csv", index=False)

    # 3. Future proposed plans (PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION)
    plans = {
        "M08B_PROPOSED_FIVE_FOLD_SENSITIVITY_PLAN.md": (
            "# M08B Proposed 5-Fold Sensitivity Plan\n\n"
            "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
            "Evaluate top M08A Track I & II candidates across the frozen 5-fold `Series + Image` split manifest (`protocol_b_series_image_5fold.csv`) with fold-local `AU04` augmentation.\n"
        ),
        "M08B_PROPOSED_LOSO_EXECUTION_PLAN.md": (
            "# M08B Proposed Protocol C LOSO Execution Plan\n\n"
            "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
            "Evaluate cross-series generalization via Leave-One-Series-Out (`Series` holdout) on frozen finalists.\n"
        ),
        "M08C_PROPOSED_STATISTICAL_ANALYSIS_PLAN.md": (
            "# M08C Proposed Cluster-Aware Statistical Analysis Plan\n\n"
            "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
            "Cluster-bootstrap / `image_group`-clustered paired inference and Bland-Altman LoA uncertainty on M08A OOF predictions.\n"
        ),
        "REFERENCE_TRACK_PROPOSED_EXECUTION_PLAN.md": (
            "# Reference Track Proposed Execution Plan\n\n"
            "- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n\n"
            "Separate non-competing reference evaluation comparing `DLMwidth` / `AEDwidth` and literature baselines against Protocol B finalists.\n"
        ),
    }
    for fname, txt in plans.items():
        (run_dir / "m08_planning" / fname).write_text(txt, encoding="utf-8")

    # 4. After-integrity check (9 environments & protected files)
    before = json.loads((run_dir / "verification" / "M08A_BEFORE_INTEGRITY.json").read_text(encoding="utf-8"))
    after_envs = [capture_env_snapshot(v) for v in VENV_NAMES]
    after_prot = [
        {
            "path": rel,
            "exists": (REPO_ROOT / rel).exists(),
            "size_bytes": (REPO_ROOT / rel).stat().st_size if (REPO_ROOT / rel).exists() else None,
            "sha256": sha256_file(REPO_ROOT / rel) if (REPO_ROOT / rel).exists() else None,
        }
        for rel in PROTECTED_FILES
    ]
    env_unchanged = (before["environments"] == after_envs)
    prot_unchanged = (before["protected_files"] == after_prot)
    after_integrity = {
        "run_id": active["run_id"],
        "captured_at": dt.datetime.now().isoformat(),
        "environments_unchanged": env_unchanged,
        "protected_files_unchanged": prot_unchanged,
        "environments": after_envs,
        "protected_files": after_prot,
    }
    (run_dir / "verification" / "M08A_AFTER_INTEGRITY.json").write_text(json.dumps(after_integrity, indent=2), encoding="utf-8")
    assert env_unchanged, "Environment integrity changed during M08A!"
    assert prot_unchanged, "Protected files changed during M08A!"

    # 5. Package review bundle & partitioned prediction evidence archives
    for_review = REPO_ROOT / "for_review"
    for_review.mkdir(parents=True, exist_ok=True)

    review_entries = []
    for sub in ["preflight", "audit", "splits", "synthetic_readiness", "metrics", "verification", "figures", "reports", "m08_planning", "resource_logs"]:
        for fp in sorted((run_dir / sub).rglob("*")):
            if fp.is_file():
                review_entries.append((fp, f"{active['run_id']}/{fp.relative_to(run_dir).as_posix()}"))
    for fp in [
        run_dir / "execution" / "M08A_BUDGET_LEDGER_EXPORT.csv",
        run_dir / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml",
        run_dir / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv",
        run_dir / "data_prep" / "M08A_FROZEN_PERTURBATION_REGISTER.yaml",
        REPO_ROOT / "notebooks" / "10_M08A_protocol_b_multi_paradigm_robustness_analysis.ipynb",
        REPO_ROOT / "notebooks" / "10_M08A_protocol_b_multi_paradigm_robustness_analysis.html",
    ]:
        if fp.is_file():
            arc = fp.relative_to(REPO_ROOT).as_posix() if not fp.is_relative_to(run_dir) else f"{active['run_id']}/{fp.relative_to(run_dir).as_posix()}"
            review_entries.append((fp, arc))

    archive_records = []
    archive_records.append(_zip_files(for_review / "M08A_review_package.zip", review_entries))

    # Partition prediction files by model group
    groups = {
        "M08A_prediction_evidence_tree_boost.zip": lambda name: name.startswith(("ML", "RF")),
        "M08A_prediction_evidence_deep_tabular.zip": lambda name: name.startswith("DL"),
        "M08A_prediction_evidence_hy03.zip": lambda name: name.startswith("HY03"),
        "M08A_prediction_evidence_signal_foundation.zip": lambda name: name.startswith(("SG", "FM")),
    }
    pred_files = sorted((run_dir / "predictions").glob("*.csv.gz"))
    idx_rows = []
    for zname, pred_fn in groups.items():
        grp_files = [fp for fp in pred_files if pred_fn(fp.name)]
        if not grp_files:
            continue
        entries = [(fp, fp.name) for fp in grp_files]
        rec = _zip_files(for_review / zname, entries)
        archive_records.append(rec)
        for fp in grp_files:
            idx_rows.append({"archive_name": zname, "member_name": fp.name, "size_bytes": fp.stat().st_size, "sha256": sha256_file(fp)})

    pd.DataFrame(idx_rows).to_csv(for_review / "M08A_PREDICTION_ARCHIVE_INDEX.csv", index=False)
    sha_lines = [f"{r['sha256']}  {r['archive_name']}" for r in archive_records]
    (for_review / "SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")

    (run_dir / "verification" / "M08A_ARCHIVE_INTEGRITY_VERIFICATION.json").write_text(
        json.dumps({"archives": archive_records, "env_unchanged": env_unchanged, "protected_unchanged": prot_unchanged}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"archives": archive_records, "env_unchanged": env_unchanged, "protected_unchanged": prot_unchanged}, indent=2))


if __name__ == "__main__":
    main()
