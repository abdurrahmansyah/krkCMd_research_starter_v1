"""Complete M08B2 Synthetic Readiness: finalize SR05 timeout and run SR06 (FM03), SR07 (HY03 e2e), SR08 (HY03 cap)."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08b2_synthetic_readiness import CKPT_PATH, TIER_S_PROBE, _make_synth_npz
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08b2_ledger import M08B2SyntheticBudgetLedger

REMAINING_JOBS = [
    {"job_id": "SR06", "model_id": "FM03", "venv": ".venv-foundation", "n_rows": 16806, "epochs": None, "tol": 0.10, "purpose": "FM03 16806x501 CUDA Context A/B capacity & 0.10 um readiness"},
    {"job_id": "SR07", "model_id": "HY03_SINGLE_RAW", "venv": ".venv-deep", "n_rows": 256, "epochs": 5, "tol": 1e-5, "purpose": "Actual HY03 persistence, TargetStandardizer (std_train), load_and_verify_hy03 end-to-end"},
    {"job_id": "SR08", "model_id": "HY03_SINGLE_RAW", "venv": ".venv-deep", "n_rows": 33612, "epochs": 2, "tol": 1e-5, "purpose": "HY03 33612x501 DataLoader 2-epoch capacity & reload"},
]


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt").read_text(encoding="utf-8").strip())
    sr_dir = run_dir / "synthetic_readiness"
    ledger = M08B2SyntheticBudgetLedger(sr_dir / "m08b2_synthetic_budget.sqlite", run_id=run_dir.name, max_jobs=8, cumulative_cap_sec=3600.0, require_existing=True)

    # Finalize SR05 timeout cleanly without overwriting SR01-SR04
    ledger.finish_job("SR05", passed=False, detail="TimeoutExpired at 600.0s synthetic cap (SG06 16806x501 CPU)", elapsed_override=600.0)

    # Patch _sr_worker.py to use expected_std_train
    runner_py = sr_dir / "_sr_worker.py"
    txt = runner_py.read_text(encoding="utf-8").replace("expected_sd_train=", "expected_std_train=")
    runner_py.write_text(txt, encoding="utf-8")

    for i, job in enumerate(REMAINING_JOBS):
        jid = job["job_id"]
        data_meta = _make_synth_npz(sr_dir / f"{jid}_data.npz", job["n_rows"], 10 + i)
        spec_p = sr_dir / f"{jid}_spec.json"
        spec_p.write_text(
            json.dumps({**job, "out_dir": str(sr_dir), "data_npz": data_meta["path"], "probe_npz": str(TIER_S_PROBE), "ckpt_path": str(CKPT_PATH)}),
            encoding="utf-8",
        )
        ledger.start_job(jid, model_id=job["model_id"], budget_sec=600.0)
        py_exe = REPO_ROOT / job["venv"] / "Scripts" / "python.exe"
        try:
            proc = subprocess.run([str(py_exe), str(runner_py), str(spec_p)], cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=600)
            res_p = sr_dir / f"{jid}_result.json"
            if proc.returncode == 0 and res_p.is_file():
                r = json.loads(res_p.read_text(encoding="utf-8"))
                ok = float(r["max_abs_diff_um"]) <= float(job["tol"])
                el = ledger.finish_job(jid, passed=ok, detail=f"max_diff={r['max_abs_diff_um']:.6g}", elapsed_override=float(r["elapsed_sec"]))
                print(f"[{jid}] PASS={ok} | max_diff={r['max_abs_diff_um']:.6g} um | {el:.2f}s", flush=True)
            else:
                el = ledger.finish_job(jid, passed=False, detail=proc.stderr[-300:])
                print(f"[{jid}] FAILED ({el:.2f}s): {proc.stderr[-200:]}", flush=True)
        except subprocess.TimeoutExpired:
            el = ledger.finish_job(jid, passed=False, detail="TimeoutExpired at 600.0s", elapsed_override=600.0)
            print(f"[{jid}] TIMEOUT ({el:.2f}s)", flush=True)

    ledger.export_tables(sr_dir)
    res_df = pd.read_csv(sr_dir / "M08B2_SYNTHETIC_JOB_RESULTS.csv")
    res_df[["job_id", "model_id", "elapsed_sec", "passed", "detail"]].to_csv(sr_dir / "M08B2_SYNTHETIC_NUMERICAL_METRICS.csv", index=False)
    res_df[["job_id", "model_id", "elapsed_sec"]].to_csv(sr_dir / "M08B2_SYNTHETIC_RESOURCE_USAGE.csv", index=False)
    res_df[["job_id", "model_id", "state", "passed"]].to_csv(sr_dir / "M08B2_SYNTHETIC_OPERATION_COUNTS.csv", index=False)
    (sr_dir / "M08B2_SYNTHETIC_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({
            "jobs_completed": int(len(res_df)),
            "jobs_passed": int(res_df["passed"].sum()),
            "total_elapsed_sec": float(res_df["elapsed_sec"].sum()),
            "cumulative_cap_sec": 3600.0,
        }, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
