"""M08B1 Executable Scientific Controller (12-state lifecycle, G08-before-inference, caps, immutable acceptance)."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from typing import Any, Dict, List, Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.m08b1_scoring_worker import score_m08b1_predictions
from src.evaluation.m08b1_gates import (
    build_g01_g16_crosswalk,
    make_g08_continuation_token,
    sha256_file,
    verify_g08_fm03,
    verify_g08_non_fm03,
)
from src.evaluation.m08b1_ledger import M08B1ScientificLedger

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"


def _poll_for_file(path: Path, proc: subprocess.Popen, *, timeout_sec: float) -> bool:
    t0 = time.monotonic()
    while (time.monotonic() - t0) < timeout_sec:
        if path.is_file():
            return True
        if proc.poll() is not None:
            return path.is_file()
        time.sleep(0.1)
    return path.is_file()


def _query_gpu_vram_used_mib() -> Optional[float]:
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
            text=True,
            timeout=5.0,
        )
        return float(out.strip().splitlines()[0])
    except Exception:
        return None


def run_m08b1_slot(
    *,
    run_dir: Path,
    ledger: M08B1ScientificLedger,
    slot_row: Dict[str, Any],
    allowlist: Dict[str, Any],
    num_contracts: Dict[str, Any],
    probe_manifest: Dict[str, Any],
    eval_reg_df: pd.DataFrame,
    meta_df: pd.DataFrame,
    source_manifest_sha256: str,
    worker_cmd_override: Optional[List[str]] = None,
) -> Dict[str, Any]:
    slot_id = slot_row["slot_id"]
    pid = slot_row["pipeline_id"]
    model_id = slot_row["model_id"]
    fold_id = int(slot_row["fold_id"])
    budget_sec = float(slot_row["attempt_cap_sec"])
    p_cfg = allowlist["pipelines"][pid]

    attempt_id = f"{slot_id}__attempt_001"
    attempt_dir = run_dir / "attempts" / slot_id / "attempt_001"
    attempt_dir.mkdir(parents=True, exist_ok=True)

    ledger.register_slot(slot_id, pipeline_id=pid, model_id=model_id, fold_id=fold_id, attempt_budget_sec=budget_sec)
    t_start = ledger.reserve_slot(slot_id)

    # Verify input identity
    aug = p_cfg["augmentation"]
    if aug == "AU00":
        fit_meta = allowlist["fit_clean_meta"][str(fold_id)]
        aug_hash = "AU00_CLEAN_ONLY"
    else:
        fit_meta = allowlist["aug_meta"][f"{fold_id}__{aug}"]
        aug_hash = fit_meta["file_sha256"]

    fold_eval_df = eval_reg_df.loc[eval_reg_df["new_fold"] == fold_id].sort_values("condition_id")
    eval_items = fold_eval_df[["condition_id", "new_matrix_path", "new_file_sha256"]].to_dict(orient="records")
    eval_reg_hash = hashlib.sha256(json.dumps(eval_items, sort_keys=True).encode("utf-8")).hexdigest()
    num_contract_hash = hashlib.sha256(json.dumps(num_contracts[model_id], sort_keys=True).encode("utf-8")).hexdigest()

    art_dir = run_dir / ("context_evidence" if model_id == "FM03" else "fitted_artifacts")
    art_dir.mkdir(parents=True, exist_ok=True)
    art_ext = ".pt" if model_id == "HY03_SINGLE_RAW" else ".pkl"
    artifact_path = art_dir / f"{slot_id}{art_ext}"

    spec_path = attempt_dir / "worker_spec.json"
    spec: Dict[str, Any] = {
        "run_id": allowlist["run_id"],
        "attempt_id": attempt_id,
        "slot_id": slot_id,
        "pipeline_id": pid,
        "role_id": p_cfg["role_id"],
        "model_id": model_id,
        "fold_id": fold_id,
        "representation": p_cfg["representation"],
        "augmentation": aug,
        "config": p_cfg["config"],
        "config_sha256": p_cfg["config_sha256"],
        "source_manifest_sha256": source_manifest_sha256,
        "attempt_dir": str(attempt_dir),
        "artifact_path": str(artifact_path),
        "fit_npz_path": fit_meta["path"],
        "expected_fit_x_sha256": fit_meta["x_sha256"],
        "expected_fit_y_sha256": fit_meta["y_sha256"],
        "probe_npz_path": probe_manifest["probe_npz"],
        "expected_probe_sha256": probe_manifest["x_probe_sha256"],
        "eval_matrices": eval_items,
    }
    if model_id == "FM03":
        spec["checkpoint_path"] = num_contracts["FM03"]["checkpoint_path"]
        spec["expected_checkpoint_sha256"] = num_contracts["FM03"]["checkpoint_sha256"]

    spec_path.write_text(json.dumps(spec, indent=2), encoding="utf-8")
    ledger.transition(slot_id, "INPUT_IDENTITY_VERIFIED", f"fit_x_sha={fit_meta['x_sha256'][:12]}")

    # Record operation start
    if model_id == "FM03":
        ledger.record_operations(slot_id, fm03_primary_ctx_started=1)
        worker_script = REPO_ROOT / "scripts" / "m08b1_fm03_worker.py"
    else:
        ledger.record_operations(slot_id, non_fm03_fits_started=1)
        worker_script = REPO_ROOT / "scripts" / "m08b1_fit_worker.py"

    py_exe = REPO_ROOT / p_cfg["venv"] / "Scripts" / "python.exe"
    cmd = worker_cmd_override if worker_cmd_override is not None else [str(py_exe), str(worker_script), "--spec-json", str(spec_path)]

    vram_before = _query_gpu_vram_used_mib()
    ledger.transition(slot_id, "FITTING_OR_CONTEXT_CONSTRUCTION", f"venv={p_cfg['venv']}")

    stdout_path = attempt_dir / "worker_stdout.log"
    stderr_path = attempt_dir / "worker_stderr.log"
    with stdout_path.open("w", encoding="utf-8") as fout, stderr_path.open("w", encoding="utf-8") as ferr:
        proc = subprocess.Popen(cmd, cwd=str(REPO_ROOT), stdout=fout, stderr=ferr)
        probe_summary_p = attempt_dir / "probe_summary.json"
        if not _poll_for_file(probe_summary_p, proc, timeout_sec=min(budget_sec, 3600.0)):
            proc.kill()
            proc.wait()
            ledger.transition(slot_id, "FAILED_FITTING_OR_CONTEXT", "Probe summary not produced")
            return {"slot_id": slot_id, "status": "FAILED_FITTING_OR_CONTEXT"}

        ledger.transition(slot_id, "FITTED_STATE_READY", "Probe summary ready")
        ledger.transition(slot_id, "NUMERICAL_VERIFICATION", "Running independent G08 verifier")

        ps = json.loads(probe_summary_p.read_text(encoding="utf-8"))
        tol = float(num_contracts[model_id]["tolerance_um"])
        if model_id == "FM03":
            g08_res = verify_g08_fm03(attempt_dir, tolerance_um=tol, expected_ckpt_sha256=num_contracts["FM03"]["checkpoint_sha256"])
            ledger.record_operations(slot_id, fm03_primary_ctx_started=1, fm03_total_ctx_completed=int(ps.get("context_constructions", 2)))
            state_id = str(ps.get("designated_context_id", f"FM03_F{fold_id}_CONTEXT_B"))
            art_sha = num_contracts["FM03"]["checkpoint_sha256"]
        else:
            g08_res = verify_g08_non_fm03(attempt_dir, model_id=model_id, tolerance_um=tol)
            ledger.record_operations(slot_id, non_fm03_fits_started=1, non_fm03_fits_completed=1)
            art_sha = str(ps.get("artifact_sha256", ""))
            state_id = f"{slot_id}:{art_sha[:16]}"

        g08_path = attempt_dir / "g08_verification.json"
        g08_path.write_text(json.dumps(g08_res, indent=2), encoding="utf-8")
        g08_hash = sha256_file(g08_path)
        ev_hash = hashlib.sha256(json.dumps(g08_res.get("evidence_hashes", {}), sort_keys=True).encode("utf-8")).hexdigest()

        decision = "PROCEED" if g08_res.get("passed") else "ABORT"
        token = make_g08_continuation_token(
            run_id=allowlist["run_id"],
            attempt_id=attempt_id,
            pipeline_id=pid,
            fold_id=fold_id,
            designated_state_id=state_id,
            numerical_contract_sha256=num_contract_hash,
            probe_input_hash=probe_manifest["x_probe_sha256"],
            paired_prediction_evidence_hash=ev_hash,
            independent_verification_result_hash=g08_hash,
            decision=decision,
        )
        (attempt_dir / "g08_handshake.json").write_text(json.dumps(token, indent=2), encoding="utf-8")

        if decision != "PROCEED":
            try:
                proc.wait(timeout=30.0)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            ledger.transition(slot_id, "FAILED_G08", "G08 numerical check failed")
            return {"slot_id": slot_id, "status": "FAILED_G08", "g08": g08_res}

        ledger.transition(slot_id, "G08_PASSED", f"token={token['token_sha256'][:12]}")
        ledger.transition(slot_id, "SCIENTIFIC_INFERENCE", "Label-free 17-condition inference")

        remaining = max(1.0, budget_sec - (time.monotonic() - t_start))
        try:
            rc = proc.wait(timeout=remaining)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            ledger.check_deadline(slot_id, phase="inference")
            return {"slot_id": slot_id, "status": "FAILED_RESOURCE_OR_RUNTIME"}

        if rc != 0:
            ledger.transition(slot_id, "FAILED_RESOURCE_OR_RUNTIME", f"Worker rc={rc}")
            return {"slot_id": slot_id, "status": "FAILED_RESOURCE_OR_RUNTIME", "returncode": rc}

    vram_after = _query_gpu_vram_used_mib()
    vram_delta = (vram_after - vram_before) if (vram_before is not None and vram_after is not None) else None

    staged_csv = attempt_dir / "staged_predictions.csv.gz"
    if not staged_csv.is_file():
        ledger.transition(slot_id, "REJECTED_NOT_ACCEPTED", "Missing staged_predictions.csv.gz")
        return {"slot_id": slot_id, "status": "REJECTED_NOT_ACCEPTED"}

    ledger.transition(slot_id, "SCORING", "Independent scoring against canonical MANwidth")
    scored_csv = attempt_dir / "staged_scored_predictions.csv.gz"
    score_json = attempt_dir / "scoring_summary.json"
    score_summary = score_m08b1_predictions(
        staged_csv_gz=staged_csv,
        meta_df=meta_df,
        scored_csv_gz=scored_csv,
        score_json_path=score_json,
        config_hash=p_cfg["config_sha256"],
        procedure_hash=p_cfg["procedure_fingerprint"],
        rep_hash=p_cfg["representation"],
        aug_hash=aug_hash,
        eval_reg_hash=eval_reg_hash,
        state_id=state_id,
        num_contract_hash=num_contract_hash,
    )

    exp_rows = int(slot_row["expected_predictions"])
    if int(score_summary["n_scored_rows"]) != exp_rows:
        ledger.transition(slot_id, "REJECTED_NOT_ACCEPTED", f"Row count mismatch {score_summary['n_scored_rows']} != {exp_rows}")
        return {"slot_id": slot_id, "status": "REJECTED_NOT_ACCEPTED"}

    if model_id == "FM03":
        ledger.record_operations(
            slot_id,
            fm03_primary_ctx_started=1,
            fm03_total_ctx_completed=int(ps.get("context_constructions", 2)),
            eval_conditions=17,
            new_predictions=exp_rows,
        )
    else:
        ledger.record_operations(
            slot_id,
            non_fm03_fits_started=1,
            non_fm03_fits_completed=1,
            eval_conditions=17,
            new_predictions=exp_rows,
        )

    pre_elapsed = ledger.check_deadline(slot_id, phase="precommit")
    crosswalk = build_g01_g16_crosswalk(
        slot_id=slot_id,
        g08_res=g08_res,
        staged_ok=True,
        scored_ok=True,
        artifact_sha256=art_sha,
        scored_sha256=score_summary["scored_predictions_sha256"],
        elapsed_sec=pre_elapsed,
        budget_sec=budget_sec,
    )
    (attempt_dir / "g01_g16_crosswalk.json").write_text(json.dumps(crosswalk, indent=2), encoding="utf-8")
    assert all(g["passed"] for g in crosswalk), f"G01-G16 gate failure in {slot_id}"
    ledger.transition(slot_id, "PRECOMMIT_VERIFIED", f"rows={exp_rows}")

    pub_dir = run_dir / "predictions"
    pub_dir.mkdir(parents=True, exist_ok=True)
    pub_file = pub_dir / f"{slot_id}__scored_predictions.csv.gz"
    if not pub_file.exists():
        shutil.copy2(scored_csv, pub_file)
    pub_sha = sha256_file(pub_file)

    acc_res = ledger.commit_and_finalize(
        slot_id,
        attempt_dir=attempt_dir,
        precommit_payload={
            "slot_id": slot_id,
            "pipeline_id": pid,
            "fold_id": fold_id,
            "precommit_elapsed_sec": pre_elapsed,
            "g01_g16_all_passed": True,
            "scored_predictions_sha256": score_summary["scored_predictions_sha256"],
            "n_scored_rows": exp_rows,
        },
        tx_payload={
            "slot_id": slot_id,
            "decision": "ACCEPTED",
            "committed_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        },
        postcommit_payload={
            "slot_id": slot_id,
            "verified": True,
            "scored_predictions_sha256": score_summary["scored_predictions_sha256"],
            "clean_mae_raw_um": score_summary["clean_mae_raw_um"],
            "overall_mae_raw_um": score_summary["overall_mae_raw_um"],
        },
        pub_payload={
            "slot_id": slot_id,
            "published_path": str(pub_file),
            "published_sha256": pub_sha,
            "n_rows": exp_rows,
        },
        scored_predictions_sha256=score_summary["scored_predictions_sha256"],
    )

    (attempt_dir / "resource_evidence.json").write_text(
        json.dumps(
            {
                "slot_id": slot_id,
                "peak_cuda_alloc_mb": ps.get("peak_cuda_alloc_mb"),
                "peak_cuda_reserved_mb": ps.get("peak_cuda_reserved_mb"),
                "peak_vram_delta_mib": vram_delta if vram_delta is not None else "NOT_RECORDED",
                "complete_elapsed_sec": acc_res["complete_elapsed_sec"],
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    return {
        "slot_id": slot_id,
        "status": "FINALIZATION_VERIFIED",
        "complete_elapsed_sec": acc_res["complete_elapsed_sec"],
        "clean_mae_raw_um": score_summary["clean_mae_raw_um"],
        "overall_mae_raw_um": score_summary["overall_mae_raw_um"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", default=None)
    parser.add_argument("--slot-ids", nargs="*", default=None)
    args = parser.parse_args()

    run_dir = Path(args.run_dir) if args.run_dir else Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").read_text(encoding="utf-8").strip())
    sg_path = run_dir / "integration_tests" / "M08B1_CORRECTIVE_SCIENTIFIC_START_GATE.json"
    assert sg_path.is_file(), f"Missing start gate: {sg_path}"
    assert json.loads(sg_path.read_text(encoding="utf-8")).get("all_tests_passed") is True, "Start gate failed!"

    src_manifest_p = run_dir / "source_snapshots" / "M08B1_PREEXECUTION_SOURCE_MANIFEST.json"
    assert src_manifest_p.is_file(), f"Missing pre-execution source manifest: {src_manifest_p}"
    src_sha = sha256_file(src_manifest_p)

    allow_p = run_dir / "authorization" / "M08B1_PIPELINE_AUTHORIZATION_ALLOWLIST.json"
    allowlist = json.loads(allow_p.read_text(encoding="utf-8"))
    num_contracts = json.loads((run_dir / "numerical_contracts" / "M08B1_NUMERICAL_CONTRACT_REGISTER.json").read_text(encoding="utf-8"))
    probe_manifest = json.loads((run_dir / "probes" / "M08B1_SYNTHETIC_PROBE_MANIFEST.json").read_text(encoding="utf-8"))
    eval_reg_df = pd.read_csv(run_dir / "evaluation_repartition" / "M08B1_EVALUATION_REPARTITION_REGISTER.csv")
    sched_df = pd.read_csv(run_dir / "feasibility" / "M08B1_FROZEN_EXECUTION_SCHEDULE.csv").sort_values("order_idx")

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = range(len(raw_df))
    meta_df = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "MANwidth"]].copy()

    caps = allowlist["caps"]
    ledger = M08B1ScientificLedger(
        run_dir / "persistent_ledger" / "m08b1_scientific_budget.sqlite",
        run_id=allowlist["run_id"],
        allowlist_sha256=sha256_file(allow_p),
        max_attempts=caps["max_primary_attempts"],
        max_non_fm03_fits=caps["max_non_fm03_fits"],
        max_fm03_primary_contexts=caps["max_fm03_primary_contexts"],
        max_fm03_total_contexts=caps["max_fm03_total_contexts"],
        max_eval_conditions=caps["max_eval_conditions"],
        max_new_predictions=caps["max_new_predictions"],
        cumulative_cap_sec=caps["cumulative_cap_sec"],
    )

    rows = sched_df.to_dict(orient="records")
    if args.slot_ids:
        rows = [r for r in rows if r["slot_id"] in set(args.slot_ids)]

    results = []
    for r in rows:
        res = run_m08b1_slot(
            run_dir=run_dir,
            ledger=ledger,
            slot_row=r,
            allowlist=allowlist,
            num_contracts=num_contracts,
            probe_manifest=probe_manifest,
            eval_reg_df=eval_reg_df,
            meta_df=meta_df,
            source_manifest_sha256=src_sha,
        )
        results.append(res)
        print(f"[{r['slot_id']}] -> {res['status']} ({res.get('complete_elapsed_sec', 0):.2f}s, clean_mae={res.get('clean_mae_raw_um')})", flush=True)

    ledger.export_tables(run_dir / "persistent_ledger")
    (run_dir / "persistent_ledger" / "M08B1_CONTROLLER_SUMMARY.json").write_text(
        json.dumps({"run_id": allowlist["run_id"], "results": results}, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
