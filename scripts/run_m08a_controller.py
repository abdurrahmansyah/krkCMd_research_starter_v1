"""M08A Controller with durable SQLite lifecycle, monotonic attempt deadlines, and 16-point evidence gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys
import time
from typing import Any, Dict, List

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08a_acceptance import evaluate_16_point_evidence
from src.evaluation.m08a_budget import BudgetLedgerError, M08ABudgetLedger


def _write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def _runner_record(res: Dict[str, Any], stage: str) -> Dict[str, Any]:
    return {
        "stage": stage,
        "returncode": res.get("returncode"),
        "timed_out": bool(res.get("timed_out", False)),
        "suspend_detected": bool(res.get("suspend_detected", False)),
        "violation_reason": res.get("violation_reason"),
        "elapsed_sec": float(res.get("elapsed_sec", 0.0)),
        "peak_rss_bytes": res.get("peak_rss_bytes"),
        "peak_vram_delta_mib": res.get("peak_gpu_used_mb"),
    }


def run_controller(
    run_dir: Path,
    *,
    manifest_path: Path,
    pipelines_filter: set[str] | None = None,
    folds_filter: set[int] | None = None,
) -> Dict[str, Any]:
    exec_dir = run_dir / "execution"
    exec_dir.mkdir(parents=True, exist_ok=True)
    db_path = exec_dir / "m08a_budget.sqlite"
    init_marker = exec_dir / ".ledger_initialized"

    require_existing = init_marker.exists()
    ledger = M08ABudgetLedger(db_path, require_existing=require_existing)
    if not init_marker.exists():
        init_marker.write_text("initialized\n", encoding="utf-8")

    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    run_id = manifest["run_id"]
    reg = yaml.safe_load((run_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml").read_text(encoding="utf-8"))
    pipe_map = {p["pipeline_id"]: p for p in reg["pipelines"]}
    eval_reg_df = pd.read_csv(run_dir / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv")
    aug_reg = yaml.safe_load((run_dir / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml").read_text(encoding="utf-8"))
    aug_by_fold = {int(r["fold"]): r for r in aug_reg["folds"]}
    fold_fps = json.loads((run_dir / "splits" / "M08A_FOLD_MEMBERSHIP_FINGERPRINTS.json").read_text(encoding="utf-8"))
    contracts_df = pd.read_csv(run_dir / "preflight" / "M08A_MODEL_PROCEDURE_CONTRACT_REGISTER.csv")
    contract_map = {r["model_id"]: r for _, r in contracts_df.iterrows()}

    summary_rows: List[Dict[str, Any]] = []

    for task in manifest["tasks"]:
        pid = task["pipeline_id"]
        fold_id = int(task["fold_id"])
        if pipelines_filter and pid not in pipelines_filter:
            continue
        if folds_filter and fold_id not in folds_filter:
            continue
        if not task.get("eligible", True):
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": task.get("ineligible_reason", "BLOCKED")})
            continue

        existing_slot = ledger.get_slot(pid, fold_id)
        if existing_slot is not None:
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": f"SKIPPED_{existing_slot['state']}"})
            continue

        pspec = dict(pipe_map[pid])
        pspec["eligible"] = True
        pspec["expected_device"] = contract_map[pspec["model_id"]]["expected_device"]
        budget_sec = 7200.0 if pspec["model_id"] == "FM03" else 1800.0

        try:
            t_start_mono = ledger.reserve_slot(run_id, pid, fold_id, attempt_id="attempt_001", attempt_budget_sec=budget_sec)
        except BudgetLedgerError as exc:
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": f"LEDGER_BLOCKED: {exc}"})
            break

        att_dir = exec_dir / pid / f"fold_{fold_id}" / "attempt_001"
        att_dir.mkdir(parents=True, exist_ok=True)
        py_exe = REPO_ROOT / pspec["env_name"] / "Scripts" / "python.exe"
        monitor_gpu = str(pspec["expected_device"]).startswith("cuda")

        # Prepare paths & hashes
        f_aug = aug_by_fold[fold_id]
        if pspec["augmentation"] == "AU00":
            train_npz = run_dir / "data_prep" / "folds" / f"fold_{fold_id}_train_clean.npz"
            exp_x_sha = f_aug["clean_array_sha256"]
            exp_y_sha = f_aug["y_clean_sha256"]
            exp_fit_rows = int(f_aug["n_clean_rows"])
        else:
            train_npz = run_dir / "data_prep" / "folds" / f"fold_{fold_id}_train_AU04.npz"
            exp_x_sha = f_aug["full_2x_array_sha256"]
            exp_y_sha = f_aug["y_2x_sha256"]
            exp_fit_rows = int(f_aug["n_total_2x_rows"])

        probe_npz = run_dir / "data_prep" / "eval_matrices" / f"fold_{fold_id}__CLEAN.npz"
        art_ext = ".pt" if pspec["artifact_type"].endswith("_pt") else (".npz" if pspec["model_id"] == "FM03" else ".pkl")
        art_dir = run_dir / ("contexts" if pspec["model_id"] == "FM03" else "artifacts")
        art_path = art_dir / f"{pid}__fold_{fold_id}{art_ext}"

        train_worker_json = att_dir / "train_worker_result.json"
        train_runner_json = att_dir / "train_runner_result.json"
        inf_worker_json = att_dir / "inf_worker_result.json"
        inf_runner_json = att_dir / "inf_runner_result.json"
        reload_probe_csv = att_dir / "reload_probe.csv"
        staged_pred_parquet = att_dir / "staged_predictions.csv.gz"
        final_pred_parquet = run_dir / "predictions" / f"{pid}__fold_{fold_id}.csv.gz"

        train_spec = {
            "pipeline_id": pid,
            "model_id": pspec["model_id"],
            "fold_id": fold_id,
            "representation": pspec["representation"],
            "augmentation": pspec["augmentation"],
            "epochs": pspec.get("epochs"),
            "config": pspec["config"],
            "config_sha256": pspec["config_sha256"],
            "train_npz_path": str(train_npz),
            "probe_npz_path": str(probe_npz),
            "expected_fit_pop_hash": exp_x_sha,
            "expected_fit_y_hash": exp_y_sha,
            "artifact_path": str(art_path),
            "train_worker_json": str(train_worker_json),
        }
        train_spec_path = att_dir / "train_spec.json"
        _write_json(train_spec_path, train_spec)

        # Stage 1: TRAINING
        ledger.transition_state(pid, fold_id, "TRAINING")
        rem_sec = ledger.remaining_deadline_sec(pid, fold_id)
        if rem_sec <= 1.0:
            ledger.transition_state(pid, fold_id, "FAILED", elapsed_sec=time.monotonic() - t_start_mono, failure_reason="Attempt deadline exhausted before training")
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": "FAILED_DEADLINE"})
            continue

        worker_script = "scripts/m08a_foundation_context_worker.py" if pspec["model_id"] == "FM03" else "scripts/m08a_training_worker.py"
        tr_res = run_monitored_subprocess(
            [str(py_exe), str(REPO_ROOT / worker_script), "--spec-json", str(train_spec_path)],
            cwd=REPO_ROOT,
            timeout_sec=int(rem_sec),
            monitor_gpu=monitor_gpu,
        )
        tr_rec = _runner_record(tr_res, "train")
        _write_json(train_runner_json, tr_rec)

        if tr_rec["returncode"] != 0 or tr_rec["timed_out"] or tr_rec["suspend_detected"] or tr_rec["violation_reason"] is not None or not train_worker_json.is_file():
            ledger.transition_state(
                pid, fold_id, "FAILED",
                elapsed_sec=time.monotonic() - t_start_mono,
                failure_reason=f"Train failed: rc={tr_rec['returncode']} to={tr_rec['timed_out']} viol={tr_rec['violation_reason']}",
            )
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": "FAILED_TRAIN"})
            continue

        ledger.transition_state(pid, fold_id, "TRAINED")
        ledger.transition_state(pid, fold_id, "EVALUATING")

        rem_sec_inf = ledger.remaining_deadline_sec(pid, fold_id)
        if rem_sec_inf <= 1.0:
            ledger.transition_state(pid, fold_id, "FAILED", elapsed_sec=time.monotonic() - t_start_mono, failure_reason="Attempt deadline exhausted before inference")
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": "FAILED_DEADLINE"})
            continue

        tw_data = json.loads(train_worker_json.read_text(encoding="utf-8"))
        fold_eval_df = eval_reg_df.loc[eval_reg_df["fold"] == fold_id].sort_values("condition_id")
        eval_items = [
            {
                "condition_id": r["condition_id"],
                "npz_path": str(run_dir / r["npz_path"]),
                "array_sha256": r["array_sha256"],
                "y_val_sha256": r["y_val_sha256"],
                "source_row_id_sha256": r["source_row_id_sha256"],
            }
            for _, r in fold_eval_df.iterrows()
        ]
        inf_spec = {
            "pipeline_id": pid,
            "model_id": pspec["model_id"],
            "fold_id": fold_id,
            "representation": pspec["representation"],
            "config": pspec["config"],
            "artifact_path": str(art_path),
            "expected_artifact_sha256": tw_data["artifact_sha256"],
            "probe_npz_path": str(probe_npz),
            "y_probe_train": tw_data["y_probe_train"],
            "reload_probe_csv": str(reload_probe_csv),
            "eval_matrices": eval_items,
            "staged_predictions_parquet": str(staged_pred_parquet),
            "inf_worker_json": str(inf_worker_json),
        }
        inf_spec_path = att_dir / "inf_spec.json"
        _write_json(inf_spec_path, inf_spec)

        # Stage 2: EVALUATING
        inf_res = run_monitored_subprocess(
            [str(py_exe), str(REPO_ROOT / "scripts" / "m08a_inference_worker.py"), "--spec-json", str(inf_spec_path)],
            cwd=REPO_ROOT,
            timeout_sec=int(rem_sec_inf),
            monitor_gpu=monitor_gpu,
        )
        inf_rec = _runner_record(inf_res, "inference")
        _write_json(inf_runner_json, inf_rec)

        clean_eval_row = fold_eval_df.loc[fold_eval_df["condition_id"] == "CLEAN"].iloc[0]
        total_elapsed = time.monotonic() - t_start_mono

        # Pre-check gates before atomic commit
        slot_now = ledger.get_slot(pid, fold_id)
        pre_gate = evaluate_16_point_evidence(
            pipeline_spec=pspec,
            fold_id=fold_id,
            attempt_id="attempt_001",
            ledger_slot=slot_now,
            train_worker_json=train_worker_json,
            train_runner_json=train_runner_json,
            inf_worker_json=inf_worker_json,
            inf_runner_json=inf_runner_json,
            artifact_path=art_path,
            reload_probe_csv=reload_probe_csv,
            predictions_parquet=staged_pred_parquet,
            eval_matrix_register_df=eval_reg_df,
            expected_fit_pop_hash=exp_x_sha,
            expected_fit_rows=exp_fit_rows,
            expected_val_ids_sha256=clean_eval_row["source_row_id_sha256"],
            expected_y_val_sha256=clean_eval_row["y_val_sha256"],
            expected_val_rows=int(clean_eval_row["n_rows"]),
            atomic_commit_ok=True,
        )
        _write_json(att_dir / "gate_report.json", pre_gate)

        if pre_gate["accepted"] and total_elapsed <= budget_sec:
            final_pred_parquet.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(staged_pred_parquet), str(final_pred_parquet))
            n_pred_rows = 17 * int(clean_eval_row["n_rows"])
            ledger.transition_state(pid, fold_id, "ACCEPTED", elapsed_sec=total_elapsed, prediction_rows=n_pred_rows)
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": "ACCEPTED", "elapsed_sec": round(total_elapsed, 2)})
        else:
            if staged_pred_parquet.exists():
                staged_pred_parquet.unlink()
            reason = f"Gate failed ({pre_gate['passed_count']}/16) or deadline ({total_elapsed:.1f}s > {budget_sec:.1f}s)"
            ledger.transition_state(pid, fold_id, "FAILED", elapsed_sec=total_elapsed, failure_reason=reason)
            summary_rows.append({"pipeline_id": pid, "fold_id": fold_id, "status": "FAILED_GATE", "reason": reason})

    return {"totals": ledger.get_totals(), "results": summary_rows}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=None)
    parser.add_argument("--pipelines", default=None)
    parser.add_argument("--folds", default=None)
    args = parser.parse_args()

    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    manifest_path = Path(args.manifest) if args.manifest else (run_dir / "preflight" / "M08A_EXECUTION_MANIFEST.yaml")
    p_filter = set(args.pipelines.split(",")) if args.pipelines else None
    f_filter = {int(x) for x in args.folds.split(",")} if args.folds else None

    out = run_controller(run_dir, manifest_path=manifest_path, pipelines_filter=p_filter, folds_filter=f_filter)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
