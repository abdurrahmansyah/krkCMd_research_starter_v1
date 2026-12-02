"""Run 26 (M08A-F) Diagnostic Controller for the 12 Bounded SG06/FM03 Synthetic Jobs."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import time

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m08af_budget import M08AFDiagnosticLedger, sha256_file


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AF_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])

    sg_gate = json.loads((run_dir / "diagnostic_authorization" / "M08AF_DIAGNOSTIC_START_GATE.json").read_text())
    if not sg_gate.get("start_gate_passed"):
        raise RuntimeError("M08AF_DIAGNOSTIC_START_GATE did not pass")

    man_p = run_dir / "diagnostic_authorization" / "M08AF_FROZEN_DIAGNOSTIC_JOB_MANIFEST.json"
    manifest = json.loads(man_p.read_text(encoding="utf-8"))
    auth_sha = sha256_file(run_dir / "governance" / "M08AF_RESEARCHER_AUTHORIZATION.md")

    ledger = M08AFDiagnosticLedger(
        run_dir / "diagnostic_ledger" / "m08af_diagnostic_budget.sqlite",
        run_id=active["run_id"],
        auth_sha256=auth_sha,
        manifest_sha256=manifest["manifest_sha256"],
    )

    art_dir = run_dir / "synthetic_artifacts"
    art_dir.mkdir(parents=True, exist_ok=True)
    job_rows = []
    res_rows = []
    op_rows = []
    dep_status = {}

    for job in manifest["jobs"]:
        jid = job["job_id"]
        mid = job["model_id"]
        dep = job.get("depends_on")
        jdir = run_dir / "synthetic_jobs" / jid

        if dep and dep_status.get(dep) != "COMPLETED":
            job_rows.append({"job_id": jid, "model_id": mid, "status": "BLOCKED_DEPENDENCY", "depends_on": dep})
            dep_status[jid] = "BLOCKED"
            continue

        t0 = time.monotonic()
        eff_budget = ledger.reserve_job(jid, mid, jdir)
        ledger.transition(jid, "RUNNING")

        py_exe = REPO_ROOT / job["env_name"] / "Scripts" / "python.exe"
        worker_script = "scripts/m08af_sg06_worker.py" if mid == "SG06" else "scripts/m08af_fm03_worker.py"

        if mid == "SG06":
            art_file = art_dir / ("SG-D01_synth.pkl" if dep == "SG-D01" else f"{jid}_synth.pkl")
            spec = {
                "job_id": jid, "tier": job["tier"], "diagnostic_mode": job["diagnostic_mode"],
                "config": job["config"], "fit_npz": job["inputs"]["fit_npz"], "probe_npz": job["inputs"]["probe_npz"],
                "expected_fit_sha256": job["inputs"]["fit_x_sha"], "expected_probe_sha256": job["inputs"]["probe_x_sha"],
                "artifact_path": str(art_file), "predictions_csv": str(jdir / f"{jid}_preds.csv.gz"),
                "worker_json": str(jdir / "worker_result.json"),
            }
        else:
            ctx_file = art_dir / (f"{dep}_ctx.npz" if dep in {"FM-D01", "FM-D02"} else f"{jid}_ctx.npz")
            spec = {
                "job_id": jid, "tier": job["tier"], "diagnostic_mode": job["diagnostic_mode"],
                "config": job["config"], "fit_npz": job["inputs"]["fit_npz"], "probe_npz": job["inputs"]["probe_npz"],
                "expected_fit_sha256": job["inputs"]["fit_x_sha"], "expected_probe_sha256": job["inputs"]["probe_x_sha"],
                "checkpoint_path": job["checkpoint_path"], "checkpoint_sha256": job["checkpoint_sha256"],
                "context_path": str(ctx_file), "predictions_csv": str(jdir / f"{jid}_preds.csv.gz"),
                "worker_json": str(jdir / "worker_result.json"),
            }

        spec_p = jdir / "job_spec.json"
        spec_p.write_text(json.dumps(spec, indent=2), encoding="utf-8")

        run_res = run_monitored_subprocess(
            [str(py_exe), str(REPO_ROOT / worker_script), "--spec-json", str(spec_p)],
            cwd=REPO_ROOT, timeout_sec=int(eff_budget), monitor_gpu=(mid == "FM03"),
        )
        elapsed = time.monotonic() - t0
        wj = jdir / "worker_result.json"
        wdata = json.loads(wj.read_text()) if wj.is_file() else {}

        ok = (
            run_res["returncode"] == 0
            and not run_res.get("timed_out", False)
            and not run_res.get("suspend_detected", False)
            and run_res.get("violation_reason") is None
            and wdata.get("status") == "COMPLETE"
        )
        n_fits = int(wdata.get("n_fits", wdata.get("n_ctx", 0)))
        n_preds = int(wdata.get("n_preds", 0))
        if ok:
            ledger.transition(jid, "COMPLETED", elapsed_sec=elapsed, n_fits=n_fits, n_preds=n_preds)
            dep_status[jid] = "COMPLETED"
        else:
            ledger.transition(jid, "FAILED", elapsed_sec=elapsed, n_fits=n_fits, n_preds=n_preds, reason=f"rc={run_res['returncode']} to={run_res.get('timed_out')}")
            dep_status[jid] = "FAILED"

        job_rows.append({
            "job_id": jid, "model_id": mid, "tier": job["tier"], "diagnostic_mode": job["diagnostic_mode"],
            "status": dep_status[jid], "elapsed_sec": round(elapsed, 2), "n_fits": n_fits, "n_preds": n_preds,
            "predictions_csv": spec["predictions_csv"] if ok else None,
        })
        op_rows.append({"job_id": jid, "model_id": mid, "n_fits_or_ctx": n_fits, "n_preds": n_preds})
        res_rows.append({
            "job_id": jid, "model_id": mid, "tier": job["tier"],
            "elapsed_sec": round(elapsed, 2),
            "peak_rss_gib": round((run_res.get("peak_rss_bytes") or 0) / (1024 ** 3), 3),
            "peak_vram_delta_mib": run_res.get("peak_gpu_used_mb"),
            "peak_cuda_alloc_mb": wdata.get("peak_cuda_alloc_mb"),
            "peak_cuda_res_mb": wdata.get("peak_cuda_res_mb"),
            "timed_out": bool(run_res.get("timed_out", False)),
            "violation_reason": run_res.get("violation_reason"),
        })

    ledger.export_jobs_df().to_csv(run_dir / "diagnostic_ledger" / "M08AF_DIAGNOSTIC_LEDGER_EXPORT.csv", index=False)
    ledger.export_events_df().to_csv(run_dir / "diagnostic_ledger" / "M08AF_DIAGNOSTIC_LIFECYCLE_EVENTS.csv", index=False)
    pd.DataFrame(job_rows).to_csv(run_dir / "numerical_evidence" / "M08AF_DIAGNOSTIC_JOB_RESULTS.csv", index=False)
    pd.DataFrame(op_rows).to_csv(run_dir / "numerical_evidence" / "M08AF_DIAGNOSTIC_MODEL_OPERATION_COUNTS.csv", index=False)
    pd.DataFrame(res_rows).to_csv(run_dir / "resource_evidence" / "M08AF_DIAGNOSTIC_RESOURCE_USAGE.csv", index=False)

    tot_el = sum(r["elapsed_sec"] for r in job_rows if "elapsed_sec" in r)
    (run_dir / "diagnostic_ledger" / "M08AF_DIAGNOSTIC_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({"jobs_completed": sum(1 for r in job_rows if r["status"] == "COMPLETED"), "jobs_total": len(job_rows), "total_elapsed_sec": round(tot_el, 2), "cumulative_cap_sec": 3600.0}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"jobs": job_rows, "total_elapsed_sec": round(tot_el, 2)}, indent=2))


if __name__ == "__main__":
    main()
