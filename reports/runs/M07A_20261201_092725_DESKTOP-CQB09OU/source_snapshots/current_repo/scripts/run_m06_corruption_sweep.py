"""
scripts/run_m06_corruption_sweep.py

Write M06_EXECUTION_MANIFEST.yaml and execute the deterministic frozen-model
corruption inference sweep across all READY M06 models.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m06_preflight import M06_ROSTER_STATUS

ENV_PY = {
    "baseline": REPO_ROOT / ".venv" / "Scripts" / "python.exe",
    "boost": REPO_ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "deep": REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "tabr": REPO_ROOT / ".venv-tabr" / "Scripts" / "python.exe",
    "signal_tf": REPO_ROOT / ".venv-signal-tf" / "Scripts" / "python.exe",
    "signal_hydra": REPO_ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
    "foundation": REPO_ROOT / ".venv-foundation" / "Scripts" / "python.exe",
}


def main() -> None:
    run_dirs = sorted((REPO_ROOT / "reports" / "runs").glob("M06_*"))
    run_dir = run_dirs[-1]

    readiness_df = pd.read_csv(run_dir / "artifact_readiness" / "M06_MODEL_ARTIFACT_READINESS.csv")
    cond_manifest = pd.read_csv(run_dir / "perturbation_audit" / "M06_CORRUPTION_GENERATION_MANIFEST.csv")
    corrupt_conds = [c for c in cond_manifest["condition_id"].tolist() if c != "CLEAN"]
    assert len(corrupt_conds) == 16

    ready_models = [
        str(r["model_id"])
        for _, r in readiness_df.iterrows()
        if str(r["readiness_status"]).startswith("READY_")
    ]
    blocked_models = [
        {"model_id": str(r["model_id"]), "status": str(r["readiness_status"]), "notes": str(r.get("notes", ""))}
        for _, r in readiness_df.iterrows()
        if not str(r["readiness_status"]).startswith("READY_")
    ]

    exec_manifest = {
        "run_id": run_dir.name,
        "approval_basis": ["D-009A-J", "D-010A-E", "D-011A-J", "D-012A-F", "D-013A-I"],
        "ready_full_sweep_models": ready_models,
        "blocked_models": blocked_models,
        "clean_condition": "CLEAN",
        "corrupted_conditions": corrupt_conds,
        "expected_full_sweep_pairs": len(ready_models) * 17,
        "expected_full_sweep_rows": len(ready_models) * 17 * 3060,
        "resource_limits": {
            "max_worker_ram_gib": 64,
            "min_ram_reserve_gib": 16,
            "max_gpu_vram_gib": 20,
            "min_gpu_reserve_gib": 2.5,
            "max_cpu_threads": 16,
        },
        "scheduling_policy": "deterministic_serial_warm_immutable_reuse",
    }
    (run_dir / "governance" / "M06_EXECUTION_MANIFEST.yaml").write_text(
        yaml.safe_dump(exec_manifest, sort_keys=False), encoding="utf-8"
    )

    status_rows: List[Dict[str, Any]] = []
    attempt_rows: List[Dict[str, Any]] = []
    failure_rows: List[Dict[str, Any]] = []
    resource_rows: List[Dict[str, Any]] = []

    # Record CLEAN from clean_parity + blocked models
    for _, r in readiness_df.iterrows():
        mid = str(r["model_id"])
        st = str(r["readiness_status"])
        if st.startswith("READY_"):
            status_rows.append({
                "model_id": mid,
                "condition_id": "CLEAN",
                "status": "COMPLETE",
                "execution_mode": "CLEAN_PARITY_VERIFIED",
                "predict_sec": r.get("clean_predict_sec"),
            })
        else:
            for cid in ["CLEAN"] + corrupt_conds:
                status_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "status": "BLOCKED",
                    "execution_mode": st,
                    "predict_sec": None,
                })
                failure_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "status": st,
                    "reason": str(r.get("notes", "")),
                })

    # Execute 16 corrupted conditions for each READY model
    cond_arg = ",".join(corrupt_conds)
    for mid in ready_models:
        meta = M06_ROSTER_STATUS[mid]
        py_exe = ENV_PY[meta["env"]]
        timeout_s = 3600 if mid in {"FM03", "SG06", "SG04", "DL04"} else 600

        res = run_monitored_subprocess(
            [
                str(py_exe),
                str(REPO_ROOT / "src" / "evaluation" / "m06_inference_worker.py"),
                "--run-dir", str(run_dir),
                "--model-id", mid,
                "--mode", "run_conditions",
                "--conditions", cond_arg,
            ],
            cwd=str(REPO_ROOT),
            timeout_sec=timeout_s,
            monitor_gpu=(meta["env"] in {"deep", "foundation"}),
        )

        resource_rows.append({
            "model_id": mid,
            "env": meta["env"],
            "runner_status": res.get("status"),
            "returncode": res.get("returncode"),
            "elapsed_sec": res.get("elapsed_sec"),
            "peak_rss_mb": round(float(res.get("peak_rss_bytes", 0)) / (1024 ** 2), 2) if res.get("peak_rss_bytes") else None,
            "peak_gpu_used_mb": res.get("peak_gpu_used_mb"),
            "suspend_detected": res.get("suspend_detected"),
        })

        for cid in corrupt_conds:
            wres_path = run_dir / "inference" / mid / cid / "attempt_001" / "worker_result.json"
            if wres_path.exists():
                wres = json.loads(wres_path.read_text(encoding="utf-8"))
                status_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "status": wres["status"],
                    "execution_mode": wres["execution_mode"],
                    "predict_sec": wres["predict_sec"],
                })
                attempt_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "attempt_id": "attempt_001",
                    **wres,
                })
            else:
                status_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "status": "FAILED",
                    "execution_mode": str(res.get("status")),
                    "predict_sec": None,
                })
                failure_rows.append({
                    "model_id": mid,
                    "condition_id": cid,
                    "status": "FAILED",
                    "reason": f"runner_status={res.get('status')} rc={res.get('returncode')}",
                })

    pd.DataFrame(status_rows).to_csv(run_dir / "inference" / "M06_MODEL_CONDITION_STATUS.csv", index=False)
    pd.DataFrame(attempt_rows).to_csv(run_dir / "inference" / "M06_INFERENCE_ATTEMPT_REGISTER.csv", index=False)
    pd.DataFrame(failure_rows).to_csv(run_dir / "inference" / "M06_INFERENCE_FAILURES.csv", index=False)
    pd.DataFrame(resource_rows).to_csv(run_dir / "resource_logs" / "M06_RESOURCE_USAGE.csv", index=False)

    n_complete = sum(1 for r in status_rows if r["status"] == "COMPLETE")
    print(json.dumps({"ready_models": len(ready_models), "complete_pairs": n_complete, "expected_pairs": len(ready_models) * 17}, indent=2))


if __name__ == "__main__":
    main()
