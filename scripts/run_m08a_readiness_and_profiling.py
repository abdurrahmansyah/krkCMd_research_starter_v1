"""Bounded Synthetic Readiness & Representative Resource Feasibility Gate for all 22 M08A Pipelines."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import time

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08a_acceptance import REQUIRED_17_CONDITIONS


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    reg = yaml.safe_load((run_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml").read_text(encoding="utf-8"))
    contracts_df = pd.read_csv(run_dir / "preflight" / "M08A_MODEL_PROCEDURE_CONTRACT_REGISTER.csv")
    contract_map = {r["model_id"]: r for _, r in contracts_df.iterrows()}

    sr_dir = run_dir / "synthetic_readiness"
    sr_dir.mkdir(parents=True, exist_ok=True)

    readiness_rows = []
    eligibility_map = {}

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        rng = np.random.default_rng(42)
        X_tr_c = rng.uniform(20.0, 220.0, size=(128, 501)).astype(np.float32)
        y_tr_c = rng.uniform(0.0, 80.0, size=128).astype(np.float64)
        mask = np.ones(128, dtype=bool)
        mask[:24] = False
        tr_clean_npz = tmp / "tr_clean.npz"
        np.savez(tr_clean_npz, X_tr_clean=X_tr_c, y_tr_clean=y_tr_c, inner_train_mask=mask)

        X_tr_a = np.vstack([X_tr_c, X_tr_c]).astype(np.float32)
        y_tr_a = np.concatenate([y_tr_c, y_tr_c]).astype(np.float64)
        tr_aug_npz = tmp / "tr_aug.npz"
        np.savez(tr_aug_npz, X_tr_full=X_tr_a, y_tr_full=y_tr_a)

        X_val = rng.uniform(20.0, 220.0, size=(64, 501)).astype(np.float32)
        y_val = rng.uniform(0.0, 80.0, size=64).astype(np.float64)
        ids = np.arange(64, dtype=np.int64)
        val_npz = tmp / "val_CLEAN.npz"
        np.savez(val_npz, X_val=X_val, y_val=y_val, source_row_id=ids)
        eval_item = {
            "condition_id": "CLEAN",
            "npz_path": str(val_npz),
            "array_sha256": array_sha256(X_val),
            "y_val_sha256": array_sha256(y_val),
            "source_row_id_sha256": array_sha256(ids),
        }

        for p in reg["pipelines"]:
            pid = p["pipeline_id"]
            mid = p["model_id"]
            py_exe = REPO_ROOT / p["env_name"] / "Scripts" / "python.exe"
            cfg = dict(p["config"])
            # Bound epochs/estimators for synthetic readiness only
            if "n_epochs" in cfg:
                cfg["n_epochs"] = 2
            if "max_epochs" in cfg:
                cfg["max_epochs"] = 2
            if "epochs" in cfg:
                cfg["epochs"] = 2
            if mid == "ML01" or mid == "ML02":
                cfg["n_estimators"] = 10
            if mid in {"ML04", "ML05"}:
                cfg["n_estimators"] = 10
            if mid == "ML06":
                cfg["iterations"] = 20
            if mid == "FM03":
                cfg["n_estimators"] = 2

            is_aug = p["augmentation"] != "AU00"
            tr_npz = tr_aug_npz if is_aug else tr_clean_npz
            exp_x = array_sha256(X_tr_a if is_aug else X_tr_c)
            exp_y = array_sha256(y_tr_a if is_aug else y_tr_c)
            art_ext = ".pt" if p["artifact_type"].endswith("_pt") else (".npz" if mid == "FM03" else ".pkl")
            art_path = tmp / f"{pid}{art_ext}"
            tw_json = tmp / f"{pid}_tw.json"
            iw_json = tmp / f"{pid}_iw.json"
            probe_csv = tmp / f"{pid}_probe.csv"
            pred_csv = tmp / f"{pid}_preds.csv.gz"

            tr_spec = tmp / f"{pid}_tr_spec.json"
            tr_spec.write_text(json.dumps({
                "pipeline_id": pid,
                "model_id": mid,
                "fold_id": 0,
                "representation": p["representation"],
                "augmentation": p["augmentation"],
                "epochs": cfg.get("epochs"),
                "config": cfg,
                "config_sha256": p["config_sha256"],
                "train_npz_path": str(tr_npz),
                "probe_npz_path": str(val_npz),
                "expected_fit_pop_hash": exp_x,
                "expected_fit_y_hash": exp_y,
                "artifact_path": str(art_path),
                "train_worker_json": str(tw_json),
            }), encoding="utf-8")

            worker_script = "scripts/m08a_foundation_context_worker.py" if mid == "FM03" else "scripts/m08a_training_worker.py"
            monitor_gpu = str(contract_map[mid]["expected_device"]).startswith("cuda")
            tr_res = run_monitored_subprocess(
                [str(py_exe), str(REPO_ROOT / worker_script), "--spec-json", str(tr_spec)],
                cwd=REPO_ROOT,
                timeout_sec=300,
                monitor_gpu=monitor_gpu,
            )
            ok = tr_res["returncode"] == 0 and tw_json.is_file()
            reload_diff = None
            inf_ok = False
            if ok:
                tw_data = json.loads(tw_json.read_text(encoding="utf-8"))
                inf_spec = tmp / f"{pid}_inf_spec.json"
                inf_spec.write_text(json.dumps({
                    "pipeline_id": pid,
                    "model_id": mid,
                    "fold_id": 0,
                    "representation": p["representation"],
                    "config": cfg,
                    "artifact_path": str(art_path),
                    "expected_artifact_sha256": tw_data["artifact_sha256"],
                    "probe_npz_path": str(val_npz),
                    "y_probe_train": tw_data["y_probe_train"],
                    "reload_probe_csv": str(probe_csv),
                    "eval_matrices": [eval_item],
                    "staged_predictions_parquet": str(pred_csv),
                    "inf_worker_json": str(iw_json),
                }), encoding="utf-8")
                inf_res = run_monitored_subprocess(
                    [str(py_exe), str(REPO_ROOT / "scripts" / "m08a_inference_worker.py"), "--spec-json", str(inf_spec)],
                    cwd=REPO_ROOT,
                    timeout_sec=300,
                    monitor_gpu=monitor_gpu,
                )
                if inf_res["returncode"] == 0 and iw_json.is_file():
                    iw_data = json.loads(iw_json.read_text(encoding="utf-8"))
                    reload_diff = iw_data.get("reload_max_diff_um")
                    inf_ok = reload_diff is not None and float(reload_diff) <= 1e-5

            status = "PASS" if (ok and inf_ok) else "FAIL_READINESS"
            eligibility_map[pid] = (status == "PASS", status)
            readiness_rows.append({
                "pipeline_id": pid,
                "model_id": mid,
                "env_name": p["env_name"],
                "train_rc": tr_res["returncode"],
                "inf_ok": inf_ok,
                "reload_max_diff_um": reload_diff,
                "status": status,
            })

    pd.DataFrame(readiness_rows).to_csv(sr_dir / "M08A_PIPELINE_FOLD_READINESS_MATRIX.csv", index=False)

    # Freeze execution manifest (66 tasks across 22 unique pipelines x 3 folds)
    tasks = []
    for p in reg["pipelines"]:
        pid = p["pipeline_id"]
        elig, reason = eligibility_map[pid]
        for fold_id in [0, 1, 2]:
            tasks.append({
                "pipeline_id": pid,
                "fold_id": fold_id,
                "eligible": bool(elig),
                "ineligible_reason": None if elig else reason,
            })

    manifest = {
        "run_id": active["run_id"],
        "n_unique_pipelines": len(reg["pipelines"]),
        "n_tasks": len(tasks),
        "tasks": tasks,
    }
    (run_dir / "preflight" / "M08A_EXECUTION_MANIFEST.yaml").write_text(
        yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8"
    )
    n_pass = sum(1 for r in readiness_rows if r["status"] == "PASS")
    print(json.dumps({"readiness_pass": n_pass, "total": len(readiness_rows), "failures": [r for r in readiness_rows if r["status"] != "PASS"]}, indent=2))


if __name__ == "__main__":
    main()
