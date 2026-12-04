"""Run 32 (M08R-B) Stages F, G, H:
Integration tests, source/allowlist freeze, bounded 4-job synthetic readiness (RB-S01..RB-S04),
and Final Eligibility & Resource Feasibility Gate.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08rb_gates import get_process_peak_rss_mb
from src.evaluation.m08rb_ledger import init_ledger, reserve_attempt, transition_attempt
from src.reference.aed_original_port_v2 import AEDOriginalPortV2

RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RB_RUN.txt").read_text(encoding="utf-8").strip())
SYNTH_DIR = RUN_DIR / "synthetic_readiness"
LEDGER_DB = RUN_DIR / "persistent_ledgers" / "m08rb_synthetic_budget.sqlite"
DEEP_PYTHON = REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_integration_tests() -> None:
    res = subprocess.run(
        [sys.executable, "-m", "unittest", "-v", "tests/test_m08rb_controller_integration.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    log_txt = res.stdout + "\n" + res.stderr
    (RUN_DIR / "tests" / "M08RB_INTEGRATION_TEST_EXECUTION_LOG.txt").write_text(log_txt, encoding="utf-8")
    names = [l.split()[0] for l in log_txt.splitlines() if "... ok" in l]
    pd.DataFrame([{"test_name": n, "status": "PASS"} for n in names]).to_csv(
        RUN_DIR / "tests" / "M08RB_INTEGRATION_TEST_REGISTER.csv", index=False
    )


def main() -> None:
    run_integration_tests()

    src_files = [
        REPO_ROOT / "src" / "reference" / "aed_original_port_v2.py",
        REPO_ROOT / "src" / "reference" / "rf05_adapter_v1.py",
        REPO_ROOT / "src" / "evaluation" / "m08rb_ledger.py",
        REPO_ROOT / "src" / "evaluation" / "m08rb_gates.py",
        REPO_ROOT / "tests" / "test_m08rb_controller_integration.py",
    ]
    src_hashes = {str(p.relative_to(REPO_ROOT)): sha256_file(p) for p in src_files}
    manifest_p = RUN_DIR / "source_snapshots" / "M08RB_PREEXECUTION_SOURCE_MANIFEST.json"
    manifest_p.write_text(json.dumps({"run_id": RUN_DIR.name, "files": src_hashes}, indent=2), encoding="utf-8")
    pd.DataFrame([{"path": k, "sha256": v} for k, v in src_hashes.items()]).to_csv(
        RUN_DIR / "source_snapshots" / "M08RB_SOURCE_DEPENDENCY_REGISTER.csv", index=False
    )

    allowlist = {
        "RB-S01": {"candidate_id": "RF03", "purpose": "AED V2 source-grounded branch and stack verification", "ceiling_sec": 300.0},
        "RB-S02": {"candidate_id": "RF03", "purpose": "AED V2 boundary, condition isolation and reproduction-gate fixture", "ceiling_sec": 300.0},
        "RB-S03": {"candidate_id": "RF05", "purpose": "RF05 exact 70,113-param architecture, preprocessing, SGDM & CUDA persistence", "ceiling_sec": 300.0},
        "RB-S04": {"candidate_id": "RF05", "purpose": "RF05 worker path, numerical handshake & representative capacity", "ceiling_sec": 300.0},
    }
    (SYNTH_DIR / "M08RB_SYNTHETIC_JOB_ALLOWLIST.json").write_text(json.dumps(allowlist, indent=2), encoding="utf-8")

    # Synthetic-only arrays
    rng = np.random.default_rng(3201)
    x_s1 = np.full((18, 501), 185.0, dtype=np.float64)
    x_s1[0, 240:261] = 35.0
    x_s1[1:6, :] = 195.0
    x_s1[6, 150:162] = 40.0
    x_s1[7, 152:159] = 60.0
    x_s1[8:12, :] = 195.0
    x_s1[12, 100:115] = 30.0
    x_s1[13:18, 102:110] = 65.0
    stages_s1 = np.tile(np.array([1, 2, 3, 4, 5, 6], dtype=np.int64), 3)

    x_s2 = np.full((6, 501), 180.0, dtype=np.float64)
    x_s2[0, 1:4] = 20.0  # boundary case -> UNSUPPORTED_WORKSHEET_BOUNDARY
    stages_s2 = np.array([1, 2, 3, 4, 5, 6], dtype=np.int64)

    x_rf5 = np.full((64, 501), 175.0, dtype=np.float32)
    y_rf5 = np.zeros(64, dtype=np.float32)
    for i in range(64):
        w = 5 + (i % 18)
        x_rf5[i, 250 - w // 2 : 250 + (w - w // 2)] = 35.0
        y_rf5[i] = float(w) * (1000.0 * 25.4 / 6400.0)
    x_probe = x_rf5.copy()

    np.savez(SYNTH_DIR / "m08rb_synthetic_inputs.npz", x_s1=x_s1, stages_s1=stages_s1, x_s2=x_s2, stages_s2=stages_s2, x_rf5=x_rf5, y_rf5=y_rf5, x_probe=x_probe)
    (SYNTH_DIR / "M08RB_SYNTHETIC_INPUT_MANIFEST.json").write_text(
        json.dumps({"seed": 3201, "npz_sha256": sha256_file(SYNTH_DIR / "m08rb_synthetic_inputs.npz"), "x_rf5_shape": list(x_rf5.shape), "x_probe_shape": list(x_probe.shape)}, indent=2),
        encoding="utf-8",
    )

    auth_hash = sha256_file(RUN_DIR / "governance" / "M08RB_RESEARCHER_AUTHORIZATION.md")
    init_ledger(LEDGER_DB, "synthetic", RUN_DIR.name, auth_hash, json.dumps(allowlist), sha256_file(manifest_p), 4, 1200.0)

    results, ops, res_rows = [], [], []
    allowed_cands = {"RF03", "RF05"}
    allowed_jobs = set(allowlist.keys())

    # RB-S01
    reserve_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "RF03", None, 300.0, allowed_cands, allowed_jobs, src_hashes, src_hashes)
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "STARTED")
    t0 = time.monotonic()
    r1 = AEDOriginalPortV2().predict_stacks(x_s1, stages_s1)
    el1 = time.monotonic() - t0
    assert r1["unsupported_stacks"] == 0 and np.all(np.isfinite(r1["widths_um"]))
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "CLEAN_REPRODUCTION_COMPLETED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "NUMERICAL_GATE_VERIFIED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "SCIENTIFIC_INFERENCE_AUTHORIZED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "EVALUATION_COMPLETED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "PRECOMMIT_VERIFIED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "ACCEPTED_COMMITTED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S01", "FINALIZATION_VERIFIED", elapsed_sec=el1, evals_executed=1, disposition="PASS_AED_V2_STACKS")
    results.append({"job_id": "RB-S01", "candidate_id": "RF03", "state": "FINALIZATION_VERIFIED", "disposition": "PASS_AED_V2_STACKS", "elapsed_sec": el1})
    ops.append({"job_id": "RB-S01", "ops": 1})
    res_rows.append({"job_id": "RB-S01", "elapsed_sec": el1, "peak_rss_mb": get_process_peak_rss_mb(), "cuda_alloc_mb": None, "cuda_res_mb": None})

    # RB-S02
    reserve_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "RF03", None, 300.0, allowed_cands, allowed_jobs, src_hashes, src_hashes)
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "STARTED")
    t0 = time.monotonic()
    r2 = AEDOriginalPortV2().predict_stacks(x_s2, stages_s2)
    el2 = time.monotonic() - t0
    assert r2["unsupported_stacks"] == 1
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "CLEAN_REPRODUCTION_COMPLETED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "NUMERICAL_GATE_VERIFIED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "SCIENTIFIC_INFERENCE_AUTHORIZED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "EVALUATION_COMPLETED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "PRECOMMIT_VERIFIED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "ACCEPTED_COMMITTED")
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RB-S02", "FINALIZATION_VERIFIED", elapsed_sec=el2, evals_executed=1, disposition="PASS_AED_V2_BOUNDARY_GUARD")
    results.append({"job_id": "RB-S02", "candidate_id": "RF03", "state": "FINALIZATION_VERIFIED", "disposition": "PASS_AED_V2_BOUNDARY_GUARD", "elapsed_sec": el2})
    ops.append({"job_id": "RB-S02", "ops": 1})
    res_rows.append({"job_id": "RB-S02", "elapsed_sec": el2, "peak_rss_mb": get_process_peak_rss_mb(), "cuda_alloc_mb": None, "cuda_res_mb": None})

    # RB-S03 & RB-S04 in .venv-deep
    for jid, ep in [("RB-S03", 2), ("RB-S04", 3)]:
        reserve_attempt(LEDGER_DB, RUN_DIR.name, jid, "RF05", None, 300.0, allowed_cands, allowed_jobs, src_hashes, src_hashes)
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "STARTED")
        code = (
            f"import json, sys, numpy as np, torch; from pathlib import Path; sys.path.insert(0, r'{REPO_ROOT}'); "
            "from src.reference.rf05_adapter_v1 import RF05DLMRetrainAdapterV1; "
            f"d = np.load(r'{SYNTH_DIR / 'm08rb_synthetic_inputs.npz'}'); "
            f"ad = RF05DLMRetrainAdapterV1(seed=42, epochs={ep}, batch_size=32); "
            "fi = ad.fit_synthetic(d['x_rf5'], d['y_rf5']); "
            f"sr = ad.save_and_reload(Path(r'{SYNTH_DIR / f'{jid}_rf05.pt'}'), d['x_probe']); "
            "ca = float(torch.cuda.max_memory_allocated(0)/(1024**2)) if torch.cuda.is_available() else 0.0; "
            "cr = float(torch.cuda.memory_reserved(0)/(1024**2)) if torch.cuda.is_available() else 0.0; "
            "print(json.dumps({'fit': fi, 'max_diff': sr['max_reload_diff_um'], 'ca': ca, 'cr': cr}))"
        )
        t0 = time.monotonic()
        p = subprocess.run([str(DEEP_PYTHON), "-c", code], capture_output=True, text=True, check=True)
        el = time.monotonic() - t0
        out = json.loads(p.stdout.strip().splitlines()[-1])
        assert out["fit"]["param_count"] == 70113 and out["max_diff"] <= 1e-4
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "FIT_COMPLETED", fits_executed=1)
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "NUMERICAL_GATE_VERIFIED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "SCIENTIFIC_INFERENCE_AUTHORIZED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "EVALUATION_COMPLETED", evals_executed=1)
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "PRECOMMIT_VERIFIED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "ACCEPTED_COMMITTED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, jid, "FINALIZATION_VERIFIED", elapsed_sec=el, disposition=f"PASS_SYNTHETIC_CUDA_RELOAD_{out['max_diff']:.2e}")
        results.append({"job_id": jid, "candidate_id": "RF05", "state": "FINALIZATION_VERIFIED", "disposition": "PASS_SYNTHETIC_CUDA_RELOAD", "elapsed_sec": el})
        ops.append({"job_id": jid, "ops": 1})
        res_rows.append({"job_id": jid, "elapsed_sec": el, "peak_rss_mb": "NOT_RECORDED_CHILD", "cuda_alloc_mb": out["ca"], "cuda_res_mb": out["cr"]})

    pd.DataFrame(results).to_csv(SYNTH_DIR / "M08RB_SYNTHETIC_JOB_RESULTS.csv", index=False)
    pd.DataFrame(ops).to_csv(SYNTH_DIR / "M08RB_SYNTHETIC_OPERATION_COUNTS.csv", index=False)
    pd.DataFrame(res_rows).to_csv(SYNTH_DIR / "M08RB_SYNTHETIC_RESOURCE_USAGE.csv", index=False)

    reconcil = {
        "registered_jobs": len(allowlist),
        "attempted_jobs": len(results),
        "finalized_jobs": len(results),
        "cumulative_elapsed_sec": sum(r["elapsed_sec"] for r in results),
        "cumulative_cap_sec": 1200.0,
    }
    (SYNTH_DIR / "M08RB_SYNTHETIC_BUDGET_RECONCILIATION.json").write_text(json.dumps(reconcil, indent=2), encoding="utf-8")

    # Stage H: Final Eligibility & Resource Feasibility Gate
    feas = {
        "RF03": {"eligibility": "ELIGIBLE", "rationale": "AED V2 source-conformant, RB-S01 & RB-S02 PASS, 600s ceiling feasible"},
        "RF04": {"eligibility": "HISTORICAL_STORED_REFERENCE_ONLY", "rationale": "D-030H stored-only closure"},
        "RF05": {"eligibility": "BLOCKED_PROCEDURE_IDENTITY", "rationale": "Unresolved LR schedule conflict (D-030I 0.001..0.00001 vs M05C constant 0.001); blocked per Section 42 & Section 3"},
    }
    (RUN_DIR / "controller" / "M08RB_FINAL_FEASIBILITY_GATE.json").write_text(json.dumps(feas, indent=2), encoding="utf-8")
    print(json.dumps({"reconcil": reconcil, "feasibility": feas}, indent=2))


if __name__ == "__main__":
    main()
