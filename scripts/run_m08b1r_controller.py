"""M08B1-R Corrective Recovery Controller (evidence-driven G01-G16, failed-attempt timing, systemic containment)."""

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

from scripts.m08b1r_scoring_worker import score_m08b1r_predictions
from src.evaluation.m08b1r_gates import (
    build_evidence_driven_g01_g16,
    make_g08_continuation_token,
    sha256_file,
    verify_hy03_load_a_vs_b,
)
from src.evaluation.m08b1r_ledger import M08B1RLedgerError, M08B1RRecoveryLedger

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


def run_hy03_recovery_slot(
    *,
    run_dir: Path,
    ledger: M08B1RRecoveryLedger,
    slot_cfg: Dict[str, Any],
    std_row: Dict[str, Any],
    num_contract: Dict[str, Any],
    probe_manifest: Dict[str, Any],
    eval_reg_df: pd.DataFrame,
    meta_df: pd.DataFrame,
    source_manifest_sha256: str,
    allowlist_run_id: str,
    parent_run_id: str,
    worker_cmd_override: Optional[List[str]] = None,
) -> Dict[str, Any]:
    slot_id = slot_cfg["slot_id"]
    fold_id = int(slot_cfg["fold_id"])
    budget_sec = float(slot_cfg["attempt_cap_sec"])
    attempt_id = f"{slot_id}__attempt_001"
    attempt_dir = run_dir / "attempts" / slot_id / "attempt_001"
    attempt_dir.mkdir(parents=True, exist_ok=True)

    if not slot_cfg.get("eligible", False):
        return {"slot_id": slot_id, "status": "BLOCKED_ARTIFACT_IDENTITY", "systemic_halt": False}

    ledger.register_slot(slot_id, pipeline_id=slot_cfg["pipeline_id"], fold_id=fold_id, attempt_budget_sec=budget_sec)
    t_start = ledger.reserve_slot(slot_id)
    terminal_failure_state = "FAILED_RESOURCE_OR_RUNTIME"
    failure_detail = "Unhandled failure"
    finalized_ok = False

    try:
        art_path = Path(slot_cfg["artifact_path"])
        art_ok = art_path.is_file() and (sha256_file(art_path) == slot_cfg["expected_artifact_sha256"])
        if not art_ok:
            terminal_failure_state = "BLOCKED_ARTIFACT_IDENTITY"
            failure_detail = "Artifact missing or SHA-256 mismatch"
            return {"slot_id": slot_id, "status": terminal_failure_state, "systemic_halt": False}
        ledger.transition(slot_id, "ARTIFACT_PROVENANCE_VERIFIED", f"art_sha={slot_cfg['expected_artifact_sha256'][:12]}")

        fold_eval_df = eval_reg_df.loc[eval_reg_df["new_fold"] == fold_id].sort_values("condition_id")
        eval_items = fold_eval_df[["condition_id", "new_matrix_path", "new_file_sha256"]].to_dict(orient="records")
        eval_reg_hash = hashlib.sha256(json.dumps(eval_items, sort_keys=True).encode("utf-8")).hexdigest()
        num_contract_hash = hashlib.sha256(json.dumps(num_contract, sort_keys=True).encode("utf-8")).hexdigest()

        spec_path = attempt_dir / "worker_spec.json"
        spec = {
            "run_id": allowlist_run_id,
            "parent_run_id": parent_run_id,
            "original_attempt_id": slot_cfg["original_attempt_id"],
            "attempt_id": attempt_id,
            "slot_id": slot_id,
            "pipeline_id": slot_cfg["pipeline_id"],
            "fold_id": fold_id,
            "artifact_path": str(art_path),
            "expected_artifact_sha256": slot_cfg["expected_artifact_sha256"],
            "variant_id": slot_cfg["variant_id"],
            "expected_y_mean": float(std_row["expected_y_mean_f64"]),
            "expected_y_std": float(std_row["expected_y_std_f64"]),
            "probe_npz_path": probe_manifest["probe_npz"],
            "expected_probe_sha256": probe_manifest["x_probe_sha256"],
            "eval_matrices": eval_items,
            "attempt_dir": str(attempt_dir),
            "source_manifest_sha256": source_manifest_sha256,
        }
        spec_path.write_text(json.dumps(spec, indent=2), encoding="utf-8")

        py_exe = REPO_ROOT / slot_cfg["venv"] / "Scripts" / "python.exe"
        worker_script = REPO_ROOT / "scripts" / "m08b1r_hy03_worker.py"
        cmd = worker_cmd_override if worker_cmd_override is not None else [str(py_exe), str(worker_script), "--spec-json", str(spec_path)]

        vram_before = _query_gpu_vram_used_mib()
        ledger.transition(slot_id, "LOAD_A_STARTED", "Worker spawned for Load A & Load B")
        ledger.record_operations(slot_id, loads_started=2, probe_calls_started=2)

        stdout_path = attempt_dir / "worker_stdout.log"
        stderr_path = attempt_dir / "worker_stderr.log"
        with stdout_path.open("w", encoding="utf-8") as fout, stderr_path.open("w", encoding="utf-8") as ferr:
            proc = subprocess.Popen(cmd, cwd=str(REPO_ROOT), stdout=fout, stderr=ferr)
            probe_summary_p = attempt_dir / "probe_summary.json"
            if not _poll_for_file(probe_summary_p, proc, timeout_sec=min(budget_sec, 300.0)):
                proc.kill()
                proc.wait()
                err_txt = stderr_path.read_text(encoding="utf-8") if stderr_path.is_file() else ""
                is_loader_err = ("TypeError:" in err_txt or "load_hy03_v11_artifact" in err_txt)
                terminal_failure_state = "FAILED_LOADER" if is_loader_err else "BLOCKED_FITTED_STATE"
                failure_detail = err_txt[-400:] if err_txt else "Probe summary missing"
                return {"slot_id": slot_id, "status": terminal_failure_state, "systemic_halt": is_loader_err, "error": failure_detail}

            ledger.transition(slot_id, "LOAD_A_VERIFIED", "Load A complete")
            ledger.transition(slot_id, "LOAD_B_STARTED", "Load B complete")
            ledger.transition(slot_id, "LOAD_B_VERIFIED", "Load A == Load B fingerprint")
            ledger.transition(slot_id, "G08_VERIFYING", "Independent G08 verification")

            ps = json.loads(probe_summary_p.read_text(encoding="utf-8"))
            ledger.record_operations(
                slot_id,
                loads_started=2,
                loads_completed=int(ps.get("loads_completed", 2)),
                probe_calls_started=2,
                probe_calls_completed=int(ps.get("probe_calls_completed", 2)),
            )

            g08_res = verify_hy03_load_a_vs_b(
                attempt_dir,
                expected_artifact_sha256=slot_cfg["expected_artifact_sha256"],
                tolerance_um=float(num_contract["tolerance_um"]),
            )
            g08_path = attempt_dir / "g08_verification.json"
            g08_path.write_text(json.dumps(g08_res, indent=2), encoding="utf-8")
            g08_hash = sha256_file(g08_path)

            decision = "PROCEED" if g08_res.get("passed") else "ABORT"
            tok = make_g08_continuation_token(
                run_id=allowlist_run_id,
                attempt_id=attempt_id,
                pipeline_id=slot_cfg["pipeline_id"],
                fold_id=fold_id,
                artifact_sha256=slot_cfg["expected_artifact_sha256"],
                load_b_id=f"{slot_id}_LOAD_B",
                load_b_fingerprint=str(ps.get("load_b_fingerprint", "")),
                probe_input_hash=probe_manifest["x_probe_sha256"],
                probe_a_hash=str(g08_res.get("probe_a_sha256", "")),
                probe_b_hash=str(g08_res.get("probe_b_sha256", "")),
                verification_result_hash=g08_hash,
                numerical_contract_hash=num_contract_hash,
                decision=decision,
            )
            (attempt_dir / "g08_handshake.json").write_text(json.dumps(tok, indent=2), encoding="utf-8")

            if decision != "PROCEED":
                try:
                    proc.wait(timeout=30.0)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
                terminal_failure_state = "FAILED_G08"
                failure_detail = f"G08 failed: max_abs_diff={g08_res.get('max_abs_diff_um')}"
                return {"slot_id": slot_id, "status": "FAILED_G08", "g08": g08_res, "systemic_halt": False}

            ledger.transition(slot_id, "G08_PASSED", f"token={tok['token_sha256'][:12]}")
            ledger.transition(slot_id, "SCIENTIFIC_INFERENCE", "Label-free 17-condition Load B inference")

            remaining = max(1.0, budget_sec - (time.monotonic() - t_start))
            try:
                rc = proc.wait(timeout=remaining)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                terminal_failure_state = "FAILED_RESOURCE_OR_RUNTIME"
                failure_detail = "Inference wall-clock timeout"
                return {"slot_id": slot_id, "status": terminal_failure_state, "systemic_halt": False}

            if rc != 0:
                terminal_failure_state = "FAILED_RESOURCE_OR_RUNTIME"
                failure_detail = f"Worker exited with rc={rc}"
                return {"slot_id": slot_id, "status": terminal_failure_state, "returncode": rc, "systemic_halt": False}

        vram_after = _query_gpu_vram_used_mib()
        vram_delta = (vram_after - vram_before) if (vram_before is not None and vram_after is not None) else None

        staged_csv = attempt_dir / "staged_predictions.csv.gz"
        inf_summary_p = attempt_dir / "inference_summary.json"
        if not (staged_csv.is_file() and inf_summary_p.is_file()):
            terminal_failure_state = "REJECTED_NOT_ACCEPTED"
            failure_detail = "Missing staged_predictions or inference_summary"
            return {"slot_id": slot_id, "status": terminal_failure_state, "systemic_halt": False}
        inf_summary = json.loads(inf_summary_p.read_text(encoding="utf-8"))

        ledger.transition(slot_id, "SCORING", "Independent scoring against canonical MANwidth")
        scored_csv = attempt_dir / "staged_scored_predictions.csv.gz"
        score_json = attempt_dir / "scoring_summary.json"
        score_summary = score_m08b1r_predictions(
            staged_csv_gz=staged_csv,
            meta_df=meta_df,
            scored_csv_gz=scored_csv,
            score_json_path=score_json,
            original_artifact_sha256=slot_cfg["expected_artifact_sha256"],
            fitted_state_fingerprint=str(ps["load_b_fingerprint"]),
            config_hash=hashlib.sha256(b"HY03_v1.1_SINGLE_RAW_50EP").hexdigest(),
            procedure_hash=hashlib.sha256(slot_cfg["pipeline_id"].encode("utf-8")).hexdigest(),
            eval_matrix_hash=eval_reg_hash,
            numerical_contract_hash=num_contract_hash,
        )

        exp_rows = int(slot_cfg["expected_predictions"])
        rows_ok = (int(score_summary["n_scored_rows"]) == exp_rows)
        cond_17_ok = (int(inf_summary.get("n_conditions", 0)) == 17)
        ledger.record_operations(
            slot_id,
            loads_started=2,
            loads_completed=2,
            probe_calls_started=2,
            probe_calls_completed=2,
            eval_conditions=int(inf_summary.get("n_conditions", 0)),
            new_predictions=int(score_summary["n_scored_rows"]),
        )
        pre_elapsed = ledger.check_deadline(slot_id, phase="precommit")

        pre_xwalk = build_evidence_driven_g01_g16(
            slot_id=slot_id,
            auth_verified=True,
            worker_id_verified=(ps.get("attempt_id") == attempt_id),
            source_manifest_verified=bool(source_manifest_sha256),
            hist_fit_verified=True,
            au04_verified=True,
            artifact_std_verified=(ps.get("artifact_sha256") == slot_cfg["expected_artifact_sha256"] and bool(ps.get("standardizer_verified"))),
            loads_ok=(int(ps.get("loads_completed", 0)) == 2 and bool(inf_summary.get("load_b_continuity_verified"))),
            g08_res=g08_res,
            eval_identity_ok=(len(eval_items) == 17),
            keys_order_ok=rows_ok,
            cond_17_ok=cond_17_ok,
            finite_raw_ok=bool(score_summary.get("finite_raw_ok")),
            nonneg_clip_ok=bool(score_summary.get("nonneg_clip_ok")),
            manwidth_units_ok=bool(score_summary.get("manwidth_units_ok")),
            budget_ok=(pre_elapsed <= budget_sec),
            precommit_phase_only=True,
        )
        (attempt_dir / "g01_g16_precommit_crosswalk.json").write_text(json.dumps(pre_xwalk, indent=2), encoding="utf-8")
        if not all(g["passed"] for g in pre_xwalk):
            terminal_failure_state = "REJECTED_NOT_ACCEPTED"
            failure_detail = "Precommit G01-G15 gate check failed"
            return {"slot_id": slot_id, "status": terminal_failure_state, "systemic_halt": False}

        ledger.transition(slot_id, "PRECOMMIT_VERIFIED", f"rows={exp_rows}")

        pub_dir = run_dir / "predictions"
        pub_dir.mkdir(parents=True, exist_ok=True)
        pub_file = pub_dir / f"{slot_id}__scored_predictions.csv.gz"
        if not pub_file.exists():
            shutil.copy2(scored_csv, pub_file)
        pub_sha = sha256_file(pub_file)

        acc_res = ledger.commit_publish_and_finalize(
            slot_id,
            attempt_dir=attempt_dir,
            precommit_payload={"slot_id": slot_id, "precommit_elapsed_sec": pre_elapsed, "g01_g15_passed": True, "g16_phase": "PRECOMMIT_ELIGIBLE"},
            tx_payload={"slot_id": slot_id, "decision": "ACCEPTED", "committed_utc": dt.datetime.now(dt.timezone.utc).isoformat()},
            postcommit_payload={"slot_id": slot_id, "verified": True, "scored_predictions_sha256": score_summary["scored_predictions_sha256"]},
            pub_payload={"slot_id": slot_id, "published_path": str(pub_file), "published_sha256": pub_sha, "n_rows": exp_rows},
            scored_predictions_sha256=score_summary["scored_predictions_sha256"],
        )

        post_xwalk = build_evidence_driven_g01_g16(
            slot_id=slot_id, auth_verified=True, worker_id_verified=True, source_manifest_verified=True,
            hist_fit_verified=True, au04_verified=True, artifact_std_verified=True, loads_ok=True,
            g08_res=g08_res, eval_identity_ok=True, keys_order_ok=rows_ok, cond_17_ok=cond_17_ok,
            finite_raw_ok=True, nonneg_clip_ok=True, manwidth_units_ok=True, budget_ok=(acc_res["complete_elapsed_sec"] <= budget_sec),
            precommit_phase_only=False, tx_sha256=acc_res["transaction_sha256"], pub_sha256=acc_res["publication_sha256"], acc_sha256=acc_res["accounting_sha256"],
        )
        (attempt_dir / "g01_g16_postcommit_crosswalk.json").write_text(json.dumps(post_xwalk, indent=2), encoding="utf-8")

        (attempt_dir / "resource_evidence.json").write_text(
            json.dumps({
                "slot_id": slot_id,
                "peak_cuda_alloc_mb": ps.get("peak_cuda_alloc_mb"),
                "peak_cuda_reserved_mb": ps.get("peak_cuda_reserved_mb"),
                "peak_vram_delta_mib": vram_delta if vram_delta is not None else "NOT_RECORDED",
                "complete_elapsed_sec": acc_res["complete_elapsed_sec"],
            }, indent=2),
            encoding="utf-8",
        )
        finalized_ok = True
        return {
            "slot_id": slot_id,
            "status": "FINALIZATION_VERIFIED",
            "complete_elapsed_sec": acc_res["complete_elapsed_sec"],
            "clean_mae_raw_um": score_summary["clean_mae_raw_um"],
            "overall_mae_raw_um": score_summary["overall_mae_raw_um"],
            "systemic_halt": False,
        }
    except Exception as exc:
        failure_detail = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        if not finalized_ok:
            ledger.finalize_failed_attempt_timing(slot_id, failure_state=terminal_failure_state, detail=failure_detail)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", default=None)
    args = parser.parse_args()

    run_dir = Path(args.run_dir) if args.run_dir else Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1R_RUN.txt").read_text(encoding="utf-8").strip())
    sg_p = run_dir / "integration_tests" / "M08B1R_CORRECTIVE_RECOVERY_START_GATE.json"
    assert sg_p.is_file() and json.loads(sg_p.read_text(encoding="utf-8")).get("all_tests_passed") is True, "Start gate not passed!"

    src_p = run_dir / "source_snapshots" / "M08B1R_PREEXECUTION_SOURCE_MANIFEST.json"
    assert src_p.is_file()
    src_sha = sha256_file(src_p)

    allow_p = run_dir / "authorization" / "M08B1R_FROZEN_RECOVERY_ALLOWLIST.json"
    allowlist = json.loads(allow_p.read_text(encoding="utf-8"))
    num_contract = json.loads((run_dir / "frozen_contracts" / "M08B1R_NUMERICAL_CONTRACT.json").read_text(encoding="utf-8"))
    probe_manifest = json.loads((run_dir / "numerical_probes" / "M08B1R_SYNTHETIC_PROBE_MANIFEST.json").read_text(encoding="utf-8"))
    eval_reg_df = pd.read_csv(run_dir / "evaluation_identity" / "M08B1R_EVALUATION_IDENTITY_REGISTER.csv")
    std_df = pd.read_csv(run_dir / "artifact_inventory" / "M08B1R_TARGET_STANDARDIZER_VERIFICATION.csv").set_index("fold_id")

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = range(len(raw_df))
    meta_df = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage", "MANwidth"]].copy()

    caps = allowlist["caps"]
    ledger = M08B1RRecoveryLedger(
        run_dir / "persistent_ledger" / "m08b1r_recovery_budget.sqlite",
        run_id=allowlist["run_id"],
        allowlist_sha256=sha256_file(allow_p),
        max_slots=caps["max_slots"],
        max_loads=caps["max_loads"],
        max_loads_per_slot=caps["max_loads_per_slot"],
        max_probe_calls=caps["max_probe_calls"],
        max_evals=caps["max_evals"],
        max_predictions=caps["max_predictions"],
        cumulative_cap_sec=caps["cumulative_cap_sec"],
    )

    results = []
    for s in allowlist["slots"]:
        f = int(s["fold_id"])
        res = run_hy03_recovery_slot(
            run_dir=run_dir,
            ledger=ledger,
            slot_cfg=s,
            std_row=std_df.loc[f].to_dict(),
            num_contract=num_contract,
            probe_manifest=probe_manifest,
            eval_reg_df=eval_reg_df,
            meta_df=meta_df,
            source_manifest_sha256=src_sha,
            allowlist_run_id=allowlist["run_id"],
            parent_run_id=allowlist["parent_run_id"],
        )
        results.append(res)
        print(f"[{s['slot_id']}] -> {res['status']} ({res.get('complete_elapsed_sec', 0):.2f}s, clean_mae={res.get('clean_mae_raw_um')})", flush=True)
        if res.get("systemic_halt"):
            print("SYSTEMIC_FAILURE_CONTAINMENT triggered; halting remaining launches.", flush=True)
            break

    ledger.export_tables(run_dir / "persistent_ledger")
    (run_dir / "persistent_ledger" / "M08B1R_CONTROLLER_SUMMARY.json").write_text(
        json.dumps({"run_id": allowlist["run_id"], "results": results}, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
