"""M08A-C Controller: Immutable Authorization, Exclusive Attempts, Complete-Attempt Deadlines & Transactional G16."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time
from typing import Any, Dict, List

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m08ac_acceptance import (
    evaluate_g01_to_g15_precommit,
    map_runner_resource_fields,
    sha256_file,
)
from src.evaluation.m08ac_authorization import (
    AuthorizationError,
    build_immutable_allowlist,
    reconcile_execution_manifest,
)
from src.evaluation.m08ac_budget import BudgetLedgerError, M08ACBudgetLedger


def _write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def run_m08ac_controller(run_dir: Path, *, allowlist_override: Dict[str, Any] | None = None, manifest_override: Dict[str, Any] | None = None) -> Dict[str, Any]:
    m05c_freeze = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
    rep_src = REPO_ROOT / "src" / "features" / "m07a_representations.py"
    aug_src = REPO_ROOT / "src" / "features" / "m07b_augmentation.py"
    allowlist = allowlist_override or build_immutable_allowlist(m05c_freeze_path=m05c_freeze, rep_source_path=rep_src, aug_source_path=aug_src)

    manifest_path = run_dir / "authorization" / "M08AC_FROZEN_EXECUTION_MANIFEST.json"
    exec_manifest = manifest_override or json.loads(manifest_path.read_text(encoding="utf-8"))
    rec = reconcile_execution_manifest(allowlist, exec_manifest)

    start_gate_path = run_dir / "corrective_preflight" / "M08AC_SCIENTIFIC_START_GATE.json"
    start_gate = json.loads(start_gate_path.read_text(encoding="utf-8"))
    if not start_gate.get("start_gate_passed"):
        raise RuntimeError("M08AC_SCIENTIFIC_START_GATE did not pass; scientific execution blocked.")

    run_id = exec_manifest["run_id"]
    db_path = run_dir / "ledger" / "m08ac_budget.sqlite"
    init_marker = run_dir / "ledger" / ".ledger_initialized"
    ledger = M08ACBudgetLedger(
        db_path,
        run_id=run_id,
        allowlist_sha256=allowlist["allowlist_sha256"],
        manifest_sha256=rec["manifest_sha256"],
        require_existing=init_marker.exists(),
    )
    if not init_marker.exists():
        init_marker.write_text("initialized\n", encoding="utf-8")
    ledger.assert_no_unresolved_attempts()

    aug_reg = yaml.safe_load((run_dir / "data_identity" / "M08AC_NEW_AUGMENTATION_FINGERPRINTS.yaml").read_text(encoding="utf-8"))
    au04_reg = pd.read_csv(run_dir / "data_identity" / "M08AC_AU04_REUSE_VERIFICATION.csv")
    eval_reg_df = pd.read_csv(run_dir / "data_identity" / "M08AC_CANONICAL_EVALUATION_REUSE_REGISTER.csv")
    lf_reg_df = pd.read_csv(run_dir / "data_identity" / "M08AC_LABEL_FREE_INPUT_IDENTITY_REGISTER.csv")
    probe_reg = yaml.safe_load((run_dir / "synthetic_readiness" / "M08AC_SYNTHETIC_PROBE_REGISTER.yaml").read_text(encoding="utf-8"))
    reload_contracts = yaml.safe_load((run_dir / "synthetic_readiness" / "M08AC_FROZEN_RELOAD_CONTRACTS.yaml").read_text(encoding="utf-8"))

    accepted_index_rows: List[Dict[str, Any]] = []
    rejected_index_rows: List[Dict[str, Any]] = []
    results: List[Dict[str, Any]] = []

    for task in exec_manifest["tasks"]:
        pid = task["pipeline_id"]
        fid = int(task["fold_id"])
        existing = ledger.get_slot(pid, fid)
        if existing is not None:
            results.append({"pipeline_id": pid, "fold_id": fid, "status": f"SKIPPED_{existing['state']}"})
            continue

        pspec = allowlist["pipelines"][pid]
        mid = pspec["model_id"]
        py_exe = REPO_ROOT / pspec["env_name"] / "Scripts" / "python.exe"
        monitor_gpu = (pspec["backend"] == "cuda:0")
        att_dir = run_dir / "attempts" / pid / f"fold_{fid}" / "attempt_001"

        fold_eval = eval_reg_df.loc[eval_reg_df["fold"] == fid].sort_values("condition_id")
        clean_row = fold_eval.loc[fold_eval["condition_id"] == "CLEAN"].iloc[0]
        exp_val_rows = int(clean_row["n_rows"])
        exp_total_rows = 17 * exp_val_rows

        t_start_mono = ledger.reserve_slot(
            run_id, pid, fid,
            attempt_dir=att_dir, expected_rows=exp_total_rows, attempt_id="attempt_001",
        )

        # Resolve training NPZ & hashes
        aug_code = pspec["augmentation"]
        if aug_code == "AU04":
            arow = au04_reg.loc[au04_reg["fold_id"] == fid].iloc[0]
            train_npz = arow["npz_path"]
            exp_x_sha = arow["full_2x_array_sha256"]
            exp_y_sha = arow["y_2x_sha256"]
            exp_fit_rows = int(arow["n_total_2x_rows"])
        else:
            arow = next(r for r in aug_reg["realizations"] if r["policy_code"] == aug_code and int(r["fold_id"]) == fid)
            train_npz = arow["expanded_npz_path"]
            exp_x_sha = arow["full_2x_array_sha256"]
            exp_y_sha = arow["y_2x_sha256"]
            exp_fit_rows = int(arow["n_total_2x_rows"])

        art_path = att_dir / f"{pid}__fold_{fid}.pkl"
        tw_json = att_dir / "train_worker_result.json"
        tr_json = att_dir / "train_runner_result.json"
        iw_json = att_dir / "inf_worker_result.json"
        ir_json = att_dir / "inf_runner_result.json"
        sw_json = att_dir / "score_worker_result.json"
        probe_csv = att_dir / "reload_probe.csv"
        raw_pred_csv = att_dir / "raw_predictions.csv.gz"
        scored_pred_csv = att_dir / "staged_scored_predictions.csv.gz"
        gate_json = att_dir / "gate_report.json"

        # 1. TRAINING
        ledger.transition_state(pid, fid, "TRAINING")
        rem = ledger.remaining_deadline_sec(pid, fid)
        if rem <= 1.0:
            el = time.monotonic() - t_start_mono
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=el, failure_reason="Deadline exhausted before training")
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_DEADLINE"})
            continue

        tr_spec_path = att_dir / "train_spec.json"
        _write_json(tr_spec_path, {
            "run_id": run_id, "pipeline_id": pid, "model_id": mid, "fold_id": fid, "attempt_id": "attempt_001",
            "representation": pspec["representation"], "augmentation": aug_code, "epochs": pspec["epochs"],
            "config": pspec["config"], "config_sha256": pspec["config_sha256"],
            "train_npz_path": str(train_npz),
            "synthetic_probe_npz_path": str(probe_reg["probe_npz_path"]),
            "expected_fit_pop_hash": exp_x_sha, "expected_fit_y_hash": exp_y_sha,
            "expected_probe_hash": probe_reg["probe_array_sha256"],
            "artifact_path": str(art_path), "train_worker_json": str(tw_json),
        })
        tr_raw = run_monitored_subprocess(
            [str(py_exe), str(REPO_ROOT / "scripts" / "run_m08ac_training_worker.py"), "--spec-json", str(tr_spec_path)],
            cwd=REPO_ROOT, timeout_sec=int(rem), monitor_gpu=monitor_gpu,
        )
        tr_rec = map_runner_resource_fields(tr_raw, "train")
        _write_json(tr_json, tr_rec)

        if tr_rec["returncode"] != 0 or tr_rec["timed_out"] or tr_rec["suspend_detected"] or tr_rec["violation_reason"] is not None or not tw_json.is_file():
            el = time.monotonic() - t_start_mono
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=el, failure_reason="Training stage failed")
            rejected_index_rows.append({"pipeline_id": pid, "fold_id": fid, "stage": "TRAINING", "attempt_dir": str(att_dir)})
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_TRAINING"})
            continue

        ledger.transition_state(pid, fid, "TRAINED")
        ledger.transition_state(pid, fid, "EVALUATING")

        # 2. LABEL-FREE INFERENCE
        rem_inf = ledger.remaining_deadline_sec(pid, fid)
        if rem_inf <= 1.0:
            el = time.monotonic() - t_start_mono
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=el, failure_reason="Deadline exhausted before inference")
            rejected_index_rows.append({"pipeline_id": pid, "fold_id": fid, "stage": "EVALUATING", "attempt_dir": str(att_dir)})
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_DEADLINE"})
            continue

        tw_data = json.loads(tw_json.read_text(encoding="utf-8"))
        fold_lf = lf_reg_df.loc[lf_reg_df["fold_id"] == fid].sort_values("condition_id")
        lf_items = [
            {"condition_id": r["condition_id"], "npz_path": r["label_free_npz_path"], "array_sha256": r["array_sha256"], "source_row_id_sha256": r["source_row_id_sha256"]}
            for _, r in fold_lf.iterrows()
        ]
        inf_spec_path = att_dir / "inf_spec.json"
        _write_json(inf_spec_path, {
            "run_id": run_id, "pipeline_id": pid, "model_id": mid, "fold_id": fid, "attempt_id": "attempt_001",
            "representation": pspec["representation"], "artifact_path": str(art_path),
            "expected_artifact_sha256": tw_data["artifact_sha256"],
            "synthetic_probe_npz_path": str(probe_reg["probe_npz_path"]),
            "expected_probe_hash": probe_reg["probe_array_sha256"],
            "y_probe_orig": tw_data["y_probe_orig"],
            "reload_probe_csv": str(probe_csv),
            "label_free_eval_inputs": lf_items,
            "raw_predictions_csv": str(raw_pred_csv),
            "inf_worker_json": str(iw_json),
        })
        inf_raw = run_monitored_subprocess(
            [str(py_exe), str(REPO_ROOT / "scripts" / "run_m08ac_inference_worker.py"), "--spec-json", str(inf_spec_path)],
            cwd=REPO_ROOT, timeout_sec=int(rem_inf), monitor_gpu=monitor_gpu,
        )
        inf_rec = map_runner_resource_fields(inf_raw, "inference")
        _write_json(ir_json, inf_rec)

        if inf_rec["returncode"] != 0 or inf_rec["timed_out"] or inf_rec["suspend_detected"] or inf_rec["violation_reason"] is not None or not iw_json.is_file():
            el = time.monotonic() - t_start_mono
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=el, failure_reason="Inference stage failed")
            rejected_index_rows.append({"pipeline_id": pid, "fold_id": fid, "stage": "EVALUATING", "attempt_dir": str(att_dir)})
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_INFERENCE"})
            continue

        # 3. SEPARATE TARGET SCORING
        score_spec_path = att_dir / "score_spec.json"
        _write_json(score_spec_path, {
            "raw_predictions_csv": str(raw_pred_csv),
            "target_reference_npz_path": str(clean_row["original_npz_abs_path"]),
            "expected_val_ids_sha256": clean_row["source_row_id_sha256"],
            "expected_y_val_sha256": clean_row["y_val_sha256"],
            "scored_predictions_csv": str(scored_pred_csv),
            "score_worker_json": str(sw_json),
        })
        sc_raw = run_monitored_subprocess(
            [str(REPO_ROOT / ".venv" / "Scripts" / "python.exe"), str(REPO_ROOT / "scripts" / "run_m08ac_scoring_worker.py"), "--spec-json", str(score_spec_path)],
            cwd=REPO_ROOT, timeout_sec=120, monitor_gpu=False,
        )
        if sc_raw["returncode"] != 0 or not sw_json.is_file():
            el = time.monotonic() - t_start_mono
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=el, failure_reason="Scoring stage failed")
            rejected_index_rows.append({"pipeline_id": pid, "fold_id": fid, "stage": "SCORED", "attempt_dir": str(att_dir)})
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_SCORING"})
            continue

        ledger.transition_state(pid, fid, "SCORED")

        # 4. PRE-COMMIT G01-G15 & TRANSACTIONAL G16
        tol_um = float(reload_contracts["models"][mid]["absolute_tolerance_um"])
        slot_now = ledger.get_slot(pid, fid)
        pre_gate = evaluate_g01_to_g15_precommit(
            allowlist=allowlist, pipeline_id=pid, fold_id=fid, attempt_id="attempt_001", attempt_dir=att_dir,
            ledger_slot=slot_now, train_worker_json=tw_json, train_runner_json=tr_json,
            inf_worker_json=iw_json, inf_runner_json=ir_json, score_worker_json=sw_json,
            artifact_path=art_path, reload_probe_csv=probe_csv,
            expected_probe_sha256=probe_reg["probe_array_sha256"], expected_probe_n_rows=int(probe_reg["n_rows"]),
            reload_tolerance_um=tol_um, scored_predictions_csv=scored_pred_csv,
            eval_matrix_register_df=eval_reg_df,
            expected_fit_pop_hash=exp_x_sha, expected_fit_y_hash=exp_y_sha, expected_fit_rows=exp_fit_rows,
            expected_val_ids_sha256=clean_row["source_row_id_sha256"],
            expected_y_val_sha256=clean_row["y_val_sha256"],
            expected_val_rows=exp_val_rows,
        )

        total_elapsed = time.monotonic() - t_start_mono
        if not pre_gate["precommit_passed"] or total_elapsed > 1800.0:
            _write_json(gate_json, {**pre_gate, "g16_status": "NOT_COMMITTED"})
            ledger.transition_state(pid, fid, "FAILED", elapsed_sec=total_elapsed, failure_reason=f"Precommit failed ({pre_gate['passed_count']}/15) or deadline")
            rejected_index_rows.append({"pipeline_id": pid, "fold_id": fid, "stage": "PREACCEPTANCE", "attempt_dir": str(att_dir)})
            results.append({"pipeline_id": pid, "fold_id": fid, "status": "FAILED_PRECOMMIT"})
            continue

        ledger.transition_state(pid, fid, "PREACCEPTANCE_VERIFIED")
        pred_sha = sha256_file(scored_pred_csv)
        art_sha = sha256_file(art_path)
        _write_json(gate_json, {**pre_gate, "g16_status": "PRECOMMIT_VERIFIED"})
        gate_sha = sha256_file(gate_json)

        committed_slot = ledger.commit_acceptance_transaction(
            pid, fid,
            elapsed_sec=total_elapsed,
            prediction_rows=exp_total_rows,
            artifact_sha256=art_sha,
            scored_predictions_sha256=pred_sha,
            gate_report_sha256=gate_sha,
        )
        _write_json(gate_json, {**pre_gate, "g16_status": "TRANSACTION_COMMITTED_AND_VERIFIED", "accepted": True})
        accepted_index_rows.append({
            "pipeline_id": pid, "fold_id": fid, "approved_role": pspec["approved_role"],
            "artifact_path": str(art_path), "artifact_sha256": art_sha,
            "scored_predictions_csv": str(scored_pred_csv), "scored_predictions_sha256": pred_sha,
            "n_rows": exp_total_rows, "elapsed_sec": round(total_elapsed, 3),
        })
        results.append({"pipeline_id": pid, "fold_id": fid, "status": committed_slot["state"], "elapsed_sec": round(total_elapsed, 2)})

    if accepted_index_rows:
        pd.DataFrame(accepted_index_rows).to_csv(run_dir / "accepted_index" / "M08AC_ACCEPTED_EVIDENCE_INDEX.csv", index=False)
    if rejected_index_rows:
        pd.DataFrame(rejected_index_rows).to_csv(run_dir / "rejected_index" / "M08AC_REJECTED_EVIDENCE_REGISTER.csv", index=False)

    return {"totals": ledger.get_totals(), "results": results}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.parse_args()
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AC_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    out = run_m08ac_controller(Path(active["run_dir"]))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
