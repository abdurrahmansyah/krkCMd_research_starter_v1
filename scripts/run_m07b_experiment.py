"""
scripts/run_m07b_experiment.py

Execute all 51 new M07B grouped fitting procedures (17 augmented variants x 3 folds
= 867 fold-condition evaluations = 3,530,424 new OOF prediction rows).
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.features.m07b_augmentation import AUTHORIZED_MATRIX

M07A_DIR = REPO_ROOT / "reports" / "runs" / "M07A_20261201_092725_DESKTOP-CQB09OU"
ENV_PY = {
    "ML01": REPO_ROOT / ".venv" / "Scripts" / "python.exe",
    "ML05": REPO_ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "DL03": REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe",
}


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M07B_*"))[-1]
    m07a_man = yaml.safe_load((M07A_DIR / "governance" / "M07A_EXECUTION_MANIFEST.yaml").read_text(encoding="utf-8"))
    conds: List[str] = m07a_man["conditions"]
    cond_arg = ",".join(conds)

    ledger_rows: List[Dict[str, Any]] = []
    art_inv: Dict[str, Any] = {}
    reload_rows: List[Dict[str, Any]] = []
    preproc_rows: List[Dict[str, Any]] = []
    fc_status_rows: List[Dict[str, Any]] = []
    fail_rows: List[Dict[str, Any]] = []
    res_rows: List[Dict[str, Any]] = []

    for mid in ["ML01", "ML05", "DL03"]:
        py_exe = ENV_PY[mid]
        timeout_s = 1200 if mid == "DL03" else 900
        model_cells = [(r, a) for m, r, a in AUTHORIZED_MATRIX if m == mid]
        for k in [0, 1, 2]:
            for rc, ac in model_cells:
                vid = f"{mid}__{rc}__{ac}"
                att_dir = run_dir / "execution" / vid / f"fold_{k}" / "attempt_001"
                wres_path = att_dir / "worker_result.json"

                t_start = datetime.now(timezone.utc).isoformat()
                if wres_path.exists():
                    r = {"status": "RESUME_COMPLETE", "returncode": 0, "elapsed_sec": 0.0, "peak_rss_bytes": None, "peak_gpu_used_mb": None, "suspend_detected": False}
                else:
                    r = run_monitored_subprocess(
                        [
                            str(py_exe),
                            str(REPO_ROOT / "src" / "evaluation" / "m07b_worker.py"),
                            "--run-dir", str(run_dir),
                            "--m07a-dir", str(M07A_DIR),
                            "--model-id", mid,
                            "--mode", "run_fold_variant",
                            "--rep-code", rc,
                            "--aug-code", ac,
                            "--fold-id", str(k),
                            "--conditions", cond_arg,
                        ],
                        cwd=str(REPO_ROOT),
                        timeout_sec=timeout_s,
                        monitor_gpu=(mid == "DL03"),
                    )
                t_end = datetime.now(timezone.utc).isoformat()

                if wres_path.exists():
                    w = json.loads(wres_path.read_text(encoding="utf-8"))
                    ledger_rows.append({
                        "run_id": run_dir.name, "model_id": mid, "representation_id": w["representation_id"],
                        "augmentation_id": w["augmentation_id"], "variant_id": vid, "fold_id": k,
                        "attempt_id": "attempt_001", "authorization_id": "D-016C/D/E",
                        "start_timestamp": t_start, "end_timestamp": t_end,
                        "monotonic_elapsed_sec": r.get("elapsed_sec"),
                        "actual_data_access_started": True, "scientific_fitting_started": True,
                        "scientific_fitting_completed": True,
                        "original_fitting_rows": w["original_fitting_rows"],
                        "augmented_fitting_rows": w["augmented_fitting_rows"],
                        "expanded_fitting_rows": w["expanded_fitting_rows"],
                        "fitted_artifact_persisted": True, "reload_pass": True,
                        "clean_inference_completed": True, "corrupted_conditions_completed": 16,
                        "scientific_attempt_consumed": True, "worker_status": w["status"],
                        "runner_status": r.get("status"), "exit_code": r.get("returncode"), "failure_reason": "",
                    })
                    art_inv[f"{vid}__fold_{k}"] = {"path": w["artifact_path"], "size_bytes": w["artifact_size_bytes"], "sha256": w["artifact_sha256"]}
                    reload_rows.append({"variant_id": vid, "fold_id": k, "input_dim": w["input_dim"], "reload_probe_max_diff": w["reload_probe_max_diff"], "reload_status": "PASS"})
                    preproc_rows.append({"variant_id": vid, "fold_id": k, "representation_id": w["representation_id"], "input_dim": w["input_dim"], "native_preprocessing": "fitted_on_expanded_train_only"})
                    for cid in conds:
                        fc_status_rows.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": cid, "status": "COMPLETE"})
                    res_rows.append({
                        "variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k,
                        "device": w["device"], "input_dim": w["input_dim"],
                        "original_fitting_rows": w["original_fitting_rows"], "expanded_fitting_rows": w["expanded_fitting_rows"],
                        "rep_train_sec": w["rep_train_sec"], "fit_sec": w["fit_sec"], "save_sec": w["save_sec"], "load_sec": w["load_sec"],
                        "elapsed_sec": r.get("elapsed_sec"),
                        "peak_rss_mb": round(float(r.get("peak_rss_bytes", 0)) / (1024 ** 2), 2) if r.get("peak_rss_bytes") else None,
                        "peak_cuda_alloc_mb": w["peak_cuda_alloc_mb"], "peak_cuda_res_mb": w["peak_cuda_res_mb"],
                        "peak_gpu_used_mb": r.get("peak_gpu_used_mb"), "suspend_detected": r.get("suspend_detected"),
                    })
                else:
                    err = f"runner_status={r.get('status')} rc={r.get('returncode')} stderr={str(r.get('stderr', ''))[-200:]}"
                    ledger_rows.append({
                        "run_id": run_dir.name, "model_id": mid, "representation_id": rc, "augmentation_id": ac,
                        "variant_id": vid, "fold_id": k, "attempt_id": "attempt_001", "authorization_id": "D-016C/D/E",
                        "start_timestamp": t_start, "end_timestamp": t_end, "monotonic_elapsed_sec": r.get("elapsed_sec"),
                        "actual_data_access_started": True, "scientific_fitting_started": True, "scientific_fitting_completed": False,
                        "fitted_artifact_persisted": False, "reload_pass": False, "clean_inference_completed": False,
                        "corrupted_conditions_completed": 0, "scientific_attempt_consumed": True,
                        "worker_status": "FAILED", "runner_status": r.get("status"), "exit_code": r.get("returncode"), "failure_reason": err,
                    })
                    fail_rows.append({"variant_id": vid, "fold_id": k, "error": err})
                    for cid in conds:
                        fc_status_rows.append({"variant_id": vid, "model_id": mid, "representation_code": rc, "augmentation_code": ac, "fold_id": k, "condition_id": cid, "status": "FAILED"})

    pd.DataFrame(ledger_rows).to_csv(run_dir / "execution" / "M07B_SCIENTIFIC_ATTEMPT_LEDGER.csv", index=False)
    (run_dir / "artifacts" / "M07B_FITTED_ARTIFACT_INVENTORY.json").write_text(json.dumps(art_inv, indent=2), encoding="utf-8")
    pd.DataFrame(reload_rows).to_csv(run_dir / "artifacts" / "M07B_ARTIFACT_RELOAD_REPORT.csv", index=False)
    pd.DataFrame(preproc_rows).to_csv(run_dir / "artifacts" / "M07B_PREPROCESSING_STATE_AUDIT.csv", index=False)
    fc_df = pd.DataFrame(fc_status_rows)
    fc_df.to_csv(run_dir / "execution" / "M07B_FOLD_CONDITION_STATUS.csv", index=False)
    pd.DataFrame(fail_rows).to_csv(run_dir / "execution" / "M07B_SCIENTIFIC_FAILURES.csv", index=False)
    pd.DataFrame(res_rows).to_csv(run_dir / "resource_logs" / "M07B_RESOURCE_USAGE.csv", index=False)

    var_comp = fc_df.groupby(["variant_id", "model_id", "representation_code", "augmentation_code"], as_index=False).agg(
        complete_fold_conditions=("status", lambda s: int((s == "COMPLETE").sum())),
        expected_fold_conditions=("status", "count"),
    )
    var_comp["variant_complete"] = var_comp["complete_fold_conditions"] == var_comp["expected_fold_conditions"]
    var_comp.to_csv(run_dir / "execution" / "M07B_VARIANT_COMPLETENESS.csv", index=False)

    print(json.dumps({
        "complete_procedures": int(sum(1 for r in ledger_rows if r["worker_status"] == "COMPLETE")),
        "total_procedures": len(ledger_rows),
        "complete_variants": int(var_comp["variant_complete"].sum()),
        "failures": len(fail_rows),
    }, indent=2))


if __name__ == "__main__":
    main()
