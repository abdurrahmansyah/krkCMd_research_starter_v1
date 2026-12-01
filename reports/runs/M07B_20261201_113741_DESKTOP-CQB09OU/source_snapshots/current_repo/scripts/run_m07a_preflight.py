"""
scripts/run_m07a_preflight.py

Initialize unique M07A run directory, capture before-run integrity hashes,
and complete M06B corrective reproducibility closure (D-015A..D-015D).
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import psutil
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_preflight import semantic_config_sha256, sha256_bytes, sha256_file

M05C_DIR = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU"
M06_DIR = REPO_ROOT / "reports" / "runs" / "M06_20261130_182450_DESKTOP-CQB09OU"
M06B_DIR = REPO_ROOT / "reports" / "runs" / "M06B_20261130_205136_DESKTOP-CQB09OU"

ENV_MAP = {
    "baseline": REPO_ROOT / ".venv" / "Scripts" / "python.exe",
    "boost": REPO_ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "signal_cpu": REPO_ROOT / ".venv-signal-cpu" / "Scripts" / "python.exe",
    "deep": REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "signal_tf": REPO_ROOT / ".venv-signal-tf" / "Scripts" / "python.exe",
    "signal_hydra": REPO_ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
    "foundation": REPO_ROOT / ".venv-foundation" / "Scripts" / "python.exe",
    "tabr": REPO_ROOT / ".venv-tabr" / "Scripts" / "python.exe",
    "hpo": REPO_ROOT / ".venv-hpo" / "Scripts" / "python.exe",
}

PROTECTED_FILES = [
    "configs/baseline.yaml",
    "configs/model_registry.yaml",
    "data/raw/krkCMd_table.csv",
    "data/processed/krkCMd_table.csv",
    "reports/tables/group_split_manifest.csv",
    "notebooks/00_baseline_krkCMd.ipynb",
    "notebooks/01_M04A_scientific_screening_analysis.ipynb",
    "notebooks/02_M04B_screening_completion_analysis.ipynb",
    "notebooks/03_M05_hyperparameter_optimization_analysis.ipynb",
    "notebooks/03_M05C_hyperparameter_optimization_analysis.ipynb",
    "notebooks/04_M06_comparative_robustness_analysis.ipynb",
    "notebooks/05_M06B_robustness_closure_analysis.ipynb",
    "manuscript/krkCMd_paper_en_v0.1.docx",
    "manuscript/krkCMd_paper_id_v0.1.docx",
    "reports/runs/M05_20261127_212657_DESKTOP-CQB09OU/splits/M05_INNER_CV_MANIFEST.csv",
    "reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/frozen_selection/M05C_CONFIGURATION_FREEZE.json",
    "reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/post_hpo_validation/M05C_POST_HPO_VALIDATION_PREDICTIONS.csv",
    "reports/runs/M06_20261130_182450_DESKTOP-CQB09OU/predictions/M06_CONSOLIDATED_ROBUSTNESS_PREDICTIONS.csv.gz",
    "reports/runs/M06_20261130_182450_DESKTOP-CQB09OU/perturbation_audit/M06_CORRUPTION_FINGERPRINTS.json",
    "reports/runs/M06B_20261130_205136_DESKTOP-CQB09OU/predictions/M06B_DIAGNOSTIC_PARITY_PREDICTIONS.csv.gz",
    "reports/runs/M06B_20261130_205136_DESKTOP-CQB09OU/recovery/DL02/DL02_M06B_recovered_attempt_001.pt",
    "reports/runs/M06B_20261130_205136_DESKTOP-CQB09OU/recovery/RF05/RF05_M06B_recovered_attempt_001.pt",
]

SUBDIRS = [
    "governance", "preflight", "historical_corrections", "source_snapshots",
    "configurations", "representations", "splits", "perturbations",
    "synthetic_tests", "execution", "artifacts", "predictions",
    "metrics", "resource_logs", "figures", "notebook", "verification", "handoff",
]


def main() -> None:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M07A_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Governance
    (run_dir / "governance" / "M07A_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M07A Researcher Authorization Snapshot\n\n"
        f"- Run ID: `{run_id}`\n"
        f"- Researcher: Nur Ridho Abdurrahmansyah (ITS)\n"
        f"- Approved Decisions: `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H`, `D-015A–J`\n"
        f"- Roster: `ML01`, `ML05`, `ML06`, `DL03` × `RP00`–`RP05` (`24` variants × `3` grouped inner folds = `72` fitting procedures).\n"
        f"- Stop Gate (`D-015J`): No augmentation, no CNN/HY01–HY05, no stacking, no HPO, no full-refit, no val/test evaluation, no Protocol B/C.\n",
        encoding="utf-8",
    )

    # 2. Integrity & Environments
    git_exe = shutil.which("git") or r"C:\Program Files\Git\cmd\git.exe"
    git_head = subprocess.run([git_exe, "rev-parse", "HEAD"], cwd=str(REPO_ROOT), capture_output=True, text=True).stdout.strip()
    git_status = subprocess.run([git_exe, "status", "--short", "--branch"], cwd=str(REPO_ROOT), capture_output=True, text=True).stdout.strip()

    envs_before: Dict[str, Any] = {}
    for name, py in ENV_MAP.items():
        fr = subprocess.run([str(py), "-m", "pip", "freeze"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        py_ver = subprocess.run([str(py), "-V"], capture_output=True, text=True).stdout.strip()
        lines = [ln for ln in fr.stdout.splitlines() if ln.strip()]
        envs_before[name] = {
            "python": str(py),
            "python_version": py_ver,
            "exists": py.exists(),
            "freeze_sha256": sha256_bytes((fr.stdout.strip() + "\n").encode("utf-8")),
            "pkg_count": len(lines),
        }
    (run_dir / "verification" / "M07A_ENVIRONMENT_VERIFICATION.json").write_text(json.dumps(envs_before, indent=2), encoding="utf-8")

    files_before = {rel: sha256_file(REPO_ROOT / rel) for rel in PROTECTED_FILES if (REPO_ROOT / rel).exists()}
    (run_dir / "verification" / "M07A_BEFORE_AFTER_INTEGRITY.json").write_text(
        json.dumps({
            "run_id": run_id,
            "started_utc": datetime.now(timezone.utc).isoformat(),
            "git_head": git_head,
            "git_status_before": git_status,
            "before": {
                "environments": {k: {kk: vv for kk, vv in v.items() if kk != "python_version"} for k, v in envs_before.items()},
                "files_sha256": files_before,
            },
        }, indent=2),
        encoding="utf-8",
    )

    # 3. M06B Corrective Reproducibility Closure (Section 4)
    hc_dir = run_dir / "historical_corrections"
    dl02_m05c = json.loads((M05C_DIR / "post_hpo_validation" / "DL02" / "refit_worker_result.json").read_text(encoding="utf-8"))
    rf05_m05c = json.loads((M05C_DIR / "post_hpo_validation" / "RF05" / "refit_worker_result.json").read_text(encoding="utf-8"))
    dl02_m06b = json.loads((M06B_DIR / "recovery" / "DL02" / "DL02_RECOVERY_MEMBERSHIP_AUDIT.json").read_text(encoding="utf-8"))
    rf05_m06b = json.loads((M06B_DIR / "recovery" / "RF05" / "RF05_RECOVERY_MEMBERSHIP_AUDIT.json").read_text(encoding="utf-8"))

    mem_rec = {
        "deviation_code": "RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH",
        "DL02": {
            "m05c_opt_rows": dl02_m05c["opt_rows"],
            "m05c_es_rows": dl02_m05c["es_rows"],
            "m05c_full_refit_rows": dl02_m05c["train_rows"],
            "m05c_best_epoch": dl02_m05c["best_epoch"],
            "m06b_opt_rows": dl02_m06b["epoch_selection_opt_rows"],
            "m06b_es_rows": dl02_m06b["epoch_selection_es_rows"],
            "m06b_full_refit_rows": dl02_m06b["full_refit_rows"],
        },
        "RF05": {
            "m05c_opt_rows": rf05_m05c["opt_rows"],
            "m05c_es_rows": rf05_m05c["es_rows"],
            "m05c_full_refit_rows": rf05_m05c["train_rows"],
            "m05c_best_epoch": rf05_m05c["best_epoch"],
            "m06b_opt_rows": rf05_m06b["epoch_selection_opt_rows"],
            "m06b_es_rows": rf05_m06b["epoch_selection_es_rows"],
            "m06b_full_refit_rows": rf05_m06b["full_refit_rows"],
        },
        "note": "M06B recovery used fold!=0 (8,160/4,056) rather than M05C's 10,212/2,004 epoch-selection split, before refitting on 12,216 rows.",
    }
    (hc_dir / "M07A_M06B_MEMBERSHIP_RECONCILIATION.json").write_text(json.dumps(mem_rec, indent=2), encoding="utf-8")
    (hc_dir / "M07A_M06B_PROTOCOL_DEVIATION_RECORD.md").write_text(
        "# M06B Recovery Protocol Deviation Record (`D-015B`)\n\n"
        "- **Status:** `RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH`\n"
        "- **Historical M05C Epoch Selection:** `10,212` training / `2,004` early-stopping observations (`refit_worker_result.json`).\n"
        "- **M06B Recovery Epoch Selection:** `8,160` training (`inner_fold != 0`) / `4,056` early-stopping (`inner_fold == 0`).\n"
        "- **Implication:** Both eventually refitted on `12,216` rows, so M06B's `RECOVERED_PARITY_FAIL` (`DL02` `best_epoch=20` vs `17`; `RF05` `best_epoch=20` vs `2`) reflects BOTH the proven epoch-selection membership difference AND CUDA non-determinism. Recovered artifacts remain preserved separately and deferred (`D-015C`).\n",
        encoding="utf-8",
    )
    pd.DataFrame([
        {"model_id": "DL02", "status": "DEFERRED_RECOVERY_CANDIDATE", "m06b_outcome": "RECOVERED_PARITY_FAIL", "deviation_code": "RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH"},
        {"model_id": "RF05", "status": "DEFERRED_RECOVERY_CANDIDATE", "m06b_outcome": "RECOVERED_PARITY_FAIL", "deviation_code": "RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH"},
        {"model_id": "FM04", "status": "DEFERRED_RECOVERY_CANDIDATE", "m06b_outcome": "BLOCKED_CLEAN_PARITY", "deviation_code": "UNSEEDED_PCA_LOWRANK_IN_M04B"},
    ]).to_csv(hc_dir / "M07A_DEFERRED_RECOVERY_STATUS.csv", index=False)

    # Locate & snapshot m06b_neural_recovery.py + all repo Python files
    m06b_rec_py = REPO_ROOT / "src" / "evaluation" / "m06b_neural_recovery.py"
    hist_prov_rows = [{
        "relative_path": "src/evaluation/m06b_neural_recovery.py",
        "exists": m06b_rec_py.exists(),
        "sha256": sha256_file(m06b_rec_py) if m06b_rec_py.exists() else "",
        "provenance_status": "CURRENT_SOURCE_HISTORICAL_IDENTITY_UNRESOLVED" if m06b_rec_py.exists() else "HISTORICAL_SOURCE_UNAVAILABLE",
        "note": "Omitted from M06B_review_package.zip (m06b_neural_recovery.py was in src/ while M06B zipped RUN_DIR/source_snapshots/); recovered from repo and snapshotted in M07A.",
    }]
    pd.DataFrame(hist_prov_rows).to_csv(hc_dir / "M07A_HISTORICAL_SOURCE_PROVENANCE.csv", index=False)
    (hc_dir / "M07A_HISTORICAL_RESOURCE_LIMITATIONS.md").write_text(
        "# Historical Resource Reporting Limitations\n\n"
        "- M06 outer `runner_status` and `peak_gpu_used_mb` remain `NOT_RECORDED` without fabrication; M07A records full worker/runner/memory telemetry.\n",
        encoding="utf-8",
    )
    (hc_dir / "M07A_M06B_CLOSURE_RECORD.md").write_text(
        "# M06 / M06B Accepted Partial Closure Record (`D-015A`)\n\n"
        "- Accepted comparative robustness evidence: `13` full-sweep models × `17` conditions = `221` pairs / `676,260` predictions.\n"
        "- `DL04` TabR inner-training & retrieval membership: `9,774` rows (`2,442` ES, `0` val/test overlap).\n"
        "- `M06C` is NOT authorized.\n",
        encoding="utf-8",
    )
    (hc_dir / "M07A_CORRECTIVE_PREFLIGHT_REPORT.md").write_text(
        f"# M07A Corrective Preflight Report ({run_id})\n\n"
        "- M06B protocol deviation (`10,212/2,004` vs `8,160/4,056`), `src/evaluation/m06b_neural_recovery.py` snapshot, and `M06/M06B` partial closure documented.\n",
        encoding="utf-8",
    )

    # 4. Frozen Model Configuration Register (ML01, ML05, ML06, DL03)
    frozen_models = {}
    for mid, env_name, proc_id in [
        ("ML01", "baseline", "FULL_TRAIN_REFIT"),
        ("ML05", "boost", "FULL_TRAIN_REFIT"),
        ("ML06", "boost", "FULL_TRAIN_REFIT"),
        ("DL03", "deep", "REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS"),
    ]:
        cfg_p = M05C_DIR / "post_hpo_validation" / mid / "frozen_config.json"
        cfg = json.loads(cfg_p.read_text(encoding="utf-8"))
        frozen_models[mid] = {
            "source_run": "M05C",
            "environment": env_name,
            "procedure_id": proc_id,
            "config_file_sha256": sha256_file(cfg_p),
            "semantic_config_sha256": semantic_config_sha256(cfg),
            "seed": 42,
            "config": cfg,
        }
    (run_dir / "configurations" / "M07A_FROZEN_MODEL_CONFIGURATION_REGISTER.yaml").write_text(
        yaml.safe_dump({"models": frozen_models}, sort_keys=False), encoding="utf-8"
    )

    # 5. Source Snapshots
    snap_rows = []
    for top in ["src", "scripts", "tests"]:
        for p in sorted((REPO_ROOT / top).rglob("*.py")):
            rel = p.relative_to(REPO_ROOT).as_posix()
            dst = run_dir / "source_snapshots" / "current_repo" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)
            snap_rows.append({"relative_path": rel, "sha256": sha256_file(p), "size_bytes": p.stat().st_size})
    pd.DataFrame(snap_rows).to_csv(run_dir / "source_snapshots" / "M07A_SOURCE_SNAPSHOT_INVENTORY.csv", index=False)

    hw_vm = psutil.virtual_memory()
    disk = shutil.disk_usage(str(REPO_ROOT))
    (run_dir / "preflight" / "M07A_PREFLIGHT_REPORT.md").write_text(
        f"# M07A Preflight Report\n\n- Run ID: `{run_id}`\n- Logical CPUs: `{os.cpu_count()}`, RAM free: `{round(hw_vm.available / (1024**3), 2)} GiB`, Disk free: `{round(disk.free / (1024**3), 2)} GiB`.\n",
        encoding="utf-8",
    )

    print(json.dumps({"run_id": run_id, "run_dir": str(run_dir), "snapshots": len(snap_rows), "m06b_recovery_py_found": m06b_rec_py.exists()}, indent=2))


if __name__ == "__main__":
    main()
