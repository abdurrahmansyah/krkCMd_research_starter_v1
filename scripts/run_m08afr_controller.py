"""M08A-FR Recovery Controller: Enforces 11-state lifecycle, G08-before-inference, caps, and immutable acceptance."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from typing import Any, Callable, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.m08afr_scoring_worker import score_staged_predictions
from src.evaluation.m08afr_gates import verify_g08_fm03, verify_g08_sg06, verify_staged_predictions
from src.evaluation.m08afr_ledger import M08AFRRecoveryLedger, RecoveryLedgerError, sha256_file

PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"


def _poll_for_file(path: Path, proc: subprocess.Popen, *, timeout_sec: float) -> bool:
    t0 = time.monotonic()
    while (time.monotonic() - t0) < timeout_sec:
        if path.is_file():
            return True
        if proc.poll() is not None:
            return path.is_file()
        time.sleep(0.1)
    return path.is_file()


def run_slot_recovery(
    *,
    run_dir: Path,
    ledger: M08AFRRecoveryLedger,
    slot_cfg: Dict[str, Any],
    sg06_contract: Dict[str, Any],
    fm03_contract: Dict[str, Any],
    probe_manifest: Dict[str, Any],
    worker_cmd_override: Optional[List[str]] = None,
    target_npz_override: Optional[Path] = None,
) -> Dict[str, Any]:
    slot_id = slot_cfg["slot_id"]
    model_id = slot_cfg["model_id"]
    fold_id = int(slot_cfg["fold_id"])
    budget_sec = float(slot_cfg["wall_clock_cap_s"])

    attempt_dir = run_dir / "execution" / slot_id / "attempt_001"
    attempt_dir.mkdir(parents=True, exist_ok=True)

    ledger.register_slot(
        slot_id,
        pipeline_id=slot_cfg["pipeline_id"],
        model_id=model_id,
        fold_id=fold_id,
        recovery_mode=slot_cfg["recovery_mode"],
        attempt_budget_sec=budget_sec,
    )
    t_start = ledger.reserve_slot(slot_id)
    ledger.transition(slot_id, "PREPARING_OR_RELOADING", f"venv={slot_cfg['venv']}")

    eval_items = [
        r for r in probe_manifest["eval_matrices"] if int(r["fold_id"]) == fold_id
    ]
    spec_path = attempt_dir / "worker_spec.json"
    if model_id == "SG06":
        worker_script = REPO_ROOT / "scripts" / "m08afr_sg06_worker.py"
        clean_eval = [r for r in eval_items if r["condition"] == "CLEAN"][0]
        spec = {
            "slot_id": slot_id,
            "pipeline_id": slot_cfg["pipeline_id"],
            "model_id": "SG06",
            "fold_id": fold_id,
            "attempt_dir": str(attempt_dir),
            "artifact_path": sg06_contract["artifact_path"],
            "expected_artifact_sha256": sg06_contract["artifact_sha256"],
            "probe_npz": probe_manifest["synthetic_probe"]["path"],
            "historical_probe_input_npz": clean_eval["path"],
            "eval_matrices": eval_items,
        }
    else:
        worker_script = REPO_ROOT / "scripts" / "m08afr_fm03_worker.py"
        spec = {
            "slot_id": slot_id,
            "pipeline_id": slot_cfg["pipeline_id"],
            "model_id": "FM03",
            "fold_id": fold_id,
            "attempt_dir": str(attempt_dir),
            "checkpoint_path": fm03_contract["checkpoint_path"],
            "expected_checkpoint_sha256": fm03_contract["checkpoint_sha256"],
            "context_path": fm03_contract["contexts"][str(fold_id)]["path"],
            "config": fm03_contract["hyperparameters"],
            "probe_npz": probe_manifest["synthetic_probe"]["path"],
            "eval_matrices": eval_items,
        }
    spec_path.write_text(json.dumps(spec, indent=2), encoding="utf-8")

    py_exe = REPO_ROOT / slot_cfg["venv"] / "Scripts" / "python.exe"
    cmd = worker_cmd_override if worker_cmd_override is not None else [str(py_exe), str(worker_script), "--spec-json", str(spec_path)]

    ledger.transition(slot_id, "PROBE_RUNNING", "Worker spawned")
    stdout_path = attempt_dir / "worker_stdout.log"
    stderr_path = attempt_dir / "worker_stderr.log"
    with stdout_path.open("w", encoding="utf-8") as fout, stderr_path.open("w", encoding="utf-8") as ferr:
        proc = subprocess.Popen(cmd, cwd=str(REPO_ROOT), stdout=fout, stderr=ferr)

        probe_summary_path = attempt_dir / "probe_summary.json"
        probe_ready = _poll_for_file(probe_summary_path, proc, timeout_sec=min(budget_sec, 1800.0))
        if not probe_ready:
            proc.kill()
            proc.wait()
            ledger.transition(slot_id, "FAILED_G08", "Probe summary not produced before timeout/exit")
            return {"slot_id": slot_id, "status": "FAILED_G08", "reason": "Probe summary missing"}

        ledger.transition(slot_id, "GATE_G08_VERIFYING", "Independent G08 verification")
        if model_id == "SG06":
            g08_res = verify_g08_sg06(
                probe_summary_path,
                attempt_dir / "probe_load_a.csv",
                attempt_dir / "probe_load_b.csv",
                attempt_dir / "historical_replay.csv",
                Path(sg06_contract["historical_replay_reference_csv"]),
                tolerance_um=float(sg06_contract["prospective_tolerance_um"]),
                expected_artifact_sha256=sg06_contract["artifact_sha256"],
            )
            ledger.record_counters_and_check_caps(slot_id, sg06_refits=0, sg06_historical_replays=1)
        else:
            g08_res = verify_g08_fm03(
                probe_summary_path,
                attempt_dir / "probe_context_a.csv",
                attempt_dir / "probe_context_b.csv",
                tolerance_um=float(fm03_contract["prospective_tolerance_um"]),
                expected_ckpt_sha256=fm03_contract["checkpoint_sha256"],
            )
            ps = json.loads(probe_summary_path.read_text(encoding="utf-8"))
            ledger.record_counters_and_check_caps(slot_id, fm03_context_constructions=int(ps.get("context_constructions", 2)))

        (attempt_dir / "g08_verification.json").write_text(json.dumps(g08_res, indent=2), encoding="utf-8")

        handshake_path = attempt_dir / "g08_handshake.json"
        if not g08_res["passed"]:
            handshake_path.write_text(json.dumps({"decision": "ABORT", "gate_result": g08_res}, indent=2), encoding="utf-8")
            try:
                proc.wait(timeout=30.0)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            ledger.transition(slot_id, "FAILED_G08", f"G08 failed: {g08_res}")
            return {"slot_id": slot_id, "status": "FAILED_G08", "g08": g08_res}

        handshake_path.write_text(json.dumps({"decision": "PROCEED"}, indent=2), encoding="utf-8")
        ledger.transition(slot_id, "INFERENCING", "G08 passed; proceeding with held-out inference")

        remaining = max(1.0, budget_sec - (time.monotonic() - t_start))
        try:
            rc = proc.wait(timeout=remaining)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            ledger.check_deadline_precommit(slot_id)
            return {"slot_id": slot_id, "status": "FAILED_RESOURCE_OR_RUNTIME", "reason": "Inference timeout"}

        if rc != 0:
            ledger.transition(slot_id, "FAILED_RESOURCE_OR_RUNTIME", f"Worker exited with code {rc}")
            return {"slot_id": slot_id, "status": "FAILED_RESOURCE_OR_RUNTIME", "returncode": rc}

    # Verify staged predictions (G09-G11)
    staged_csv = attempt_dir / "staged_predictions.csv.gz"
    g09_res = verify_staged_predictions(
        staged_csv,
        expected_rows=int(slot_cfg["expected_predictions"]),
        expected_conditions=int(slot_cfg["expected_eval_conditions"]),
    )
    (attempt_dir / "g09_g11_verification.json").write_text(json.dumps(g09_res, indent=2), encoding="utf-8")
    if not g09_res["passed"]:
        ledger.transition(slot_id, "REJECTED_NOT_ACCEPTED", f"G09-G11 failed: {g09_res}")
        return {"slot_id": slot_id, "status": "REJECTED_NOT_ACCEPTED", "g09_g11": g09_res}

    # Scoring (controller-side join with canonical target)
    ledger.transition(slot_id, "SCORING", "Controller-side scoring")
    target_npz = target_npz_override or (
        REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID / "data_prep" / "eval_matrices" / f"fold_{fold_id}__CLEAN.npz"
    )
    scored_csv = attempt_dir / "staged_scored_predictions.csv.gz"
    score_json = attempt_dir / "scoring_summary.json"
    score_summary = score_staged_predictions(staged_csv, target_npz, scored_csv, score_json)

    if model_id == "SG06":
        ledger.record_counters_and_check_caps(
            slot_id,
            sg06_refits=0,
            sg06_historical_replays=1,
            eval_conditions=int(slot_cfg["expected_eval_conditions"]),
            new_predictions=int(score_summary["n_scored_rows"]),
        )
    else:
        ps = json.loads((attempt_dir / "probe_summary.json").read_text(encoding="utf-8"))
        ledger.record_counters_and_check_caps(
            slot_id,
            fm03_context_constructions=int(ps.get("context_constructions", 2)),
            eval_conditions=int(slot_cfg["expected_eval_conditions"]),
            new_predictions=int(score_summary["n_scored_rows"]),
        )

    ledger.transition(slot_id, "STAGING_COMPLETE", f"rows={score_summary['n_scored_rows']}")
    precommit_elapsed = ledger.check_deadline_precommit(slot_id)

    precommit_payload = {
        "slot_id": slot_id,
        "pipeline_id": slot_cfg["pipeline_id"],
        "fold_id": fold_id,
        "precommit_elapsed_sec": precommit_elapsed,
        "g08_passed": True,
        "g09_g11_passed": True,
        "n_scored_rows": score_summary["n_scored_rows"],
        "scored_predictions_sha256": score_summary["scored_predictions_sha256"],
    }
    tx_payload = {
        "slot_id": slot_id,
        "decision": "ACCEPTED",
        "committed_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
    }
    postcommit_payload = {
        "slot_id": slot_id,
        "verified": True,
        "scored_predictions_sha256": score_summary["scored_predictions_sha256"],
        "overall_rmse_raw": score_summary["overall_rmse_raw"],
        "overall_rmse_nonneg": score_summary["overall_rmse_nonneg"],
    }
    ledger.commit_acceptance(
        slot_id,
        attempt_dir=attempt_dir,
        precommit_payload=precommit_payload,
        transaction_payload=tx_payload,
        postcommit_payload=postcommit_payload,
        scored_predictions_sha256=score_summary["scored_predictions_sha256"],
    )

    pub_dir = run_dir / "prediction_evidence"
    pub_dir.mkdir(parents=True, exist_ok=True)
    pub_file = pub_dir / f"{slot_id}__scored_predictions.csv.gz"
    if not pub_file.exists():
        shutil.copy2(scored_csv, pub_file)
    pub_payload = {
        "slot_id": slot_id,
        "published_path": str(pub_file),
        "published_sha256": sha256_file(pub_file),
        "n_rows": score_summary["n_scored_rows"],
    }
    ledger.mark_published(slot_id, attempt_dir=attempt_dir, pub_payload=pub_payload)
    ledger.mark_finalized(slot_id, "All G01-G16 recovery checks satisfied")

    return {
        "slot_id": slot_id,
        "status": "FINALIZATION_VERIFIED",
        "accepted": True,
        "g08": g08_res,
        "score_summary": score_summary,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", default=None)
    parser.add_argument("--slot-ids", nargs="*", default=None)
    args = parser.parse_args()

    run_dir = Path(args.run_dir) if args.run_dir else Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt").read_text(encoding="utf-8").strip())
    start_gate_path = run_dir / "integration_tests" / "M08AFR_CORRECTIVE_START_GATE.json"
    assert start_gate_path.is_file(), f"Missing corrective start gate: {start_gate_path}"
    start_gate = json.loads(start_gate_path.read_text(encoding="utf-8"))
    assert start_gate.get("all_tests_passed") is True, "Corrective start gate not passed!"

    auth_dir = run_dir / "recovery_authorization"
    allowlist_path = auth_dir / "M08AFR_AUTHORIZATION_ALLOWLIST.json"
    allowlist = json.loads(allowlist_path.read_text(encoding="utf-8"))
    sg06_contract = json.loads((auth_dir / "M08AFR_SG06_NUMERICAL_CONTRACT.json").read_text(encoding="utf-8"))
    fm03_contract = json.loads((auth_dir / "M08AFR_FM03_NUMERICAL_CONTRACT.json").read_text(encoding="utf-8"))
    probe_manifest = json.loads((auth_dir / "M08AFR_PROBE_MANIFEST.json").read_text(encoding="utf-8"))

    caps = allowlist["global_caps"]
    ledger = M08AFRRecoveryLedger(
        run_dir / "recovery_ledger" / "m08afr_recovery.sqlite",
        run_id=allowlist["run_id"],
        allowlist_sha256=sha256_file(allowlist_path),
        max_slots=caps["max_slots"],
        max_sg06_refits=caps["max_sg06_refits"],
        max_fm03_context_constructions=caps["max_fm03_context_constructions"],
        max_sg06_historical_replays=caps["max_sg06_historical_replays"],
        max_fold_condition_evals=caps["max_fold_condition_evals"],
        max_new_predictions=caps["max_new_predictions"],
        cumulative_cap_sec=caps["cumulative_wall_clock_cap_s"],
    )

    slots = allowlist["allowed_slots"]
    if args.slot_ids:
        slots = [s for s in slots if s["slot_id"] in set(args.slot_ids)]

    results = []
    for s in slots:
        res = run_slot_recovery(
            run_dir=run_dir,
            ledger=ledger,
            slot_cfg=s,
            sg06_contract=sg06_contract,
            fm03_contract=fm03_contract,
            probe_manifest=probe_manifest,
        )
        results.append(res)
        print(f"[{s['slot_id']}] -> {res['status']}")

    ledger.export_tables(run_dir / "recovery_ledger")
    (run_dir / "recovery_ledger" / "controller_summary.json").write_text(
        json.dumps({"run_id": allowlist["run_id"], "results": results}, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
