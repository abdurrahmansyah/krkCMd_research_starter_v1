"""Run 19 (M07B-R) preflight: create immutable corrective run directory, manifest, and before-integrity snapshots."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import socket
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
M07A_RUN_ID = "M07A_20261201_092725_DESKTOP-CQB09OU"
M07B_RUN_ID = "M07B_20261201_113741_DESKTOP-CQB09OU"

SUBDIRS = [
    "governance",
    "preflight",
    "historical_evidence",
    "historical_corrections",
    "source_snapshots",
    "source_dependency_audit",
    "configuration_audit",
    "augmentation_audit",
    "membership_audit",
    "evaluation_identity_audit",
    "baseline_audit",
    "artifact_audit",
    "execution_audit",
    "resource_audit",
    "numerical_verification",
    "corrective_documents",
    "m07c_design",
    "m07d_planning",
    "figures",
    "verification",
    "handoff",
]

VENV_PATHS = {
    "baseline": ROOT / ".venv" / "Scripts" / "python.exe",
    "boost": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "signal_cpu": ROOT / ".venv-signal-cpu" / "Scripts" / "python.exe",
    "deep": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "signal_tf": ROOT / ".venv-signal-tf" / "Scripts" / "python.exe",
    "signal_hydra": ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
    "foundation": ROOT / ".venv-foundation" / "Scripts" / "python.exe",
    "tabr": ROOT / ".venv-tabr" / "Scripts" / "python.exe",
    "hpo": ROOT / ".venv-hpo" / "Scripts" / "python.exe",
}

PROTECTED_FILES = [
    "data/raw/krkCMd_table.csv",
    "configs/baseline.yaml",
    "configs/model_registry.yaml",
    "reports/tables/group_split_manifest.csv",
    "reports/runs/M05_20261127_212657_DESKTOP-CQB09OU/splits/M05_INNER_CV_MANIFEST.csv",
    "reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/frozen_selection/M05C_CONFIGURATION_FREEZE.json",
    "reports/runs/M06_20261130_182450_DESKTOP-CQB09OU/predictions/M06_CONSOLIDATED_ROBUSTNESS_PREDICTIONS.csv.gz",
    "reports/runs/M06B_20261130_205136_DESKTOP-CQB09OU/predictions/M06B_DIAGNOSTIC_PARITY_PREDICTIONS.csv.gz",
    f"reports/runs/{M07A_RUN_ID}/metrics/M07A_OOF_AGGREGATE_RAW.csv",
    f"reports/runs/{M07A_RUN_ID}/predictions/M07A_OOF_ML01.csv.gz",
    f"reports/runs/{M07A_RUN_ID}/predictions/M07A_OOF_ML05.csv.gz",
    f"reports/runs/{M07A_RUN_ID}/predictions/M07A_OOF_DL03.csv.gz",
    f"reports/runs/{M07A_RUN_ID}/perturbations/M07A_CORRUPTION_FINGERPRINTS.json",
    f"reports/runs/{M07A_RUN_ID}/reports/M07A_SCIENTIFIC_REPORT.md",
    "notebooks/06_M07A_controlled_preprocessing_analysis.ipynb",
    f"reports/runs/{M07B_RUN_ID}/metrics/M07B_OOF_AGGREGATE_RAW.csv",
    f"reports/runs/{M07B_RUN_ID}/predictions/M07B_OOF_ML01.csv.gz",
    f"reports/runs/{M07B_RUN_ID}/predictions/M07B_OOF_ML05.csv.gz",
    f"reports/runs/{M07B_RUN_ID}/predictions/M07B_OOF_DL03.csv.gz",
    f"reports/runs/{M07B_RUN_ID}/reports/M07B_SCIENTIFIC_REPORT.md",
    "notebooks/07_M07B_training_augmentation_analysis.ipynb",
    "manuscript/krkCMd_paper_en_v0.1.docx",
    "manuscript/krkCMd_paper_id_v0.1.docx",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def snapshot_envs() -> dict:
    out = {}
    for name, py in VENV_PATHS.items():
        if not py.exists():
            out[name] = {"python": str(py), "exists": False}
            continue
        res = subprocess.run([str(py), "-m", "pip", "freeze"], capture_output=True, text=True, timeout=60)
        pkgs = [ln for ln in res.stdout.splitlines() if ln.strip()]
        out[name] = {
            "python": str(py),
            "exists": True,
            "freeze_sha256": hashlib.sha256(res.stdout.encode("utf-8")).hexdigest().upper(),
            "pkg_count": len(pkgs),
        }
    return out


def snapshot_protected_files() -> dict:
    out = {}
    for rel in PROTECTED_FILES:
        fp = ROOT / rel
        if fp.is_file():
            out[rel] = {"status": "PRESENT", "size_bytes": fp.stat().st_size, "sha256": sha256_file(fp)}
        else:
            out[rel] = {"status": "ALREADY_MISSING", "size_bytes": None, "sha256": None}
    return out


def main() -> None:
    now = dt.datetime.now()
    host = socket.gethostname()
    run_id = f"M07BR_{now.strftime('%Y%m%d_%H%M%S')}_{host}"
    run_dir = ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    git_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True).strip()
    git_status = subprocess.check_output(["git", "status", "--short", "--branch"], cwd=str(ROOT), text=True).strip()

    auth_md = f"""# M07B-R Researcher Authorization Snapshot

- **Run ID:** `{run_id}`
- **Milestone:** `M07B-R` (Run 19 — Corrective Reproducibility Closure & HY03 Architecture Design Preparation)
- **Researcher:** Nur Ridho Abdurrahmansyah (ITS)
- **Approved Decisions:** `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H`, `D-015A–J`, `D-016A–J`, and `D-017A–J` (`docs/DECISIONS.md`).
- **Allowances:**
  - `scientific_fitting_allowance: 0`
  - `scientific_inference_allowance: 0`
  - `new_scientific_prediction_allowance: 0`
  - `hy03_executable_implementation_allowance: 0`
"""
    (run_dir / "governance" / "M07BR_RESEARCHER_AUTHORIZATION.md").write_text(auth_md, encoding="utf-8")

    manifest = {
        "run_id": run_id,
        "milestone_code": "M07B-R",
        "run_sequence": 19,
        "created_local": now.isoformat(),
        "host": host,
        "git_head": git_head,
        "parent_m07a_run_id": M07A_RUN_ID,
        "parent_m07b_run_id": M07B_RUN_ID,
        "scientific_fitting_allowance": 0,
        "scientific_inference_allowance": 0,
        "new_scientific_prediction_allowance": 0,
        "hy03_executable_implementation_allowance": 0,
        "read_only_audit_only": True,
    }
    (run_dir / "preflight" / "M07BR_EXECUTION_MANIFEST.yaml").write_text(
        yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8"
    )

    parent_ref = {
        "m07a_run_id": M07A_RUN_ID,
        "m07a_path": f"reports/runs/{M07A_RUN_ID}",
        "m07a_exists": (ROOT / "reports" / "runs" / M07A_RUN_ID).is_dir(),
        "m07b_run_id": M07B_RUN_ID,
        "m07b_path": f"reports/runs/{M07B_RUN_ID}",
        "m07b_exists": (ROOT / "reports" / "runs" / M07B_RUN_ID).is_dir(),
    }
    (run_dir / "preflight" / "M07BR_PARENT_RUN_REFERENCE.json").write_text(
        json.dumps(parent_ref, indent=2), encoding="utf-8"
    )

    envs_before = snapshot_envs()
    files_before = snapshot_protected_files()

    env_verif = {
        "run_id": run_id,
        "captured_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "before": envs_before,
        "after": None,
        "all_unchanged": None,
    }
    (run_dir / "verification" / "M07BR_ENVIRONMENT_VERIFICATION.json").write_text(
        json.dumps(env_verif, indent=2), encoding="utf-8"
    )

    integrity = {
        "run_id": run_id,
        "git_head": git_head,
        "git_status_before": git_status,
        "before": files_before,
        "after": None,
        "mismatches": [],
        "all_unchanged": None,
    }
    (run_dir / "verification" / "M07BR_BEFORE_AFTER_INTEGRITY.json").write_text(
        json.dumps(integrity, indent=2), encoding="utf-8"
    )

    preflight_md = f"""# M07B-R Preflight Report

- **Run ID:** `{run_id}`
- **Git HEAD:** `{git_head}`
- **Parent M07A Exists:** `{parent_ref['m07a_exists']}`
- **Parent M07B Exists:** `{parent_ref['m07b_exists']}`
- **Environments Snapshotted:** `{sum(1 for v in envs_before.values() if v.get('exists'))} / {len(envs_before)}`
- **Protected Files Snapshotted:** `{sum(1 for v in files_before.values() if v['status'] == 'PRESENT')} / {len(files_before)}`
- **Scientific Fitting / Inference / HY03 Code Allowance:** `0 / 0 / 0`
"""
    (run_dir / "preflight" / "M07BR_PREFLIGHT_REPORT.md").write_text(preflight_md, encoding="utf-8")

    print(json.dumps({"run_id": run_id, "run_dir": str(run_dir), "envs": len(envs_before), "protected_files": len(files_before)}, indent=2))


if __name__ == "__main__":
    main()
