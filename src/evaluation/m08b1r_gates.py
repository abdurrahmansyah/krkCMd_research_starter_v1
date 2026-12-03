"""M08B1-R Evidence-Driven G01-G16 Crosswalk, Load A/B Numerical Verifier & Cryptographic G08 Token."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_hy03_load_a_vs_b(
    attempt_dir: Path,
    *,
    expected_artifact_sha256: str,
    tolerance_um: float = 1e-5,
) -> Dict[str, Any]:
    summary_p = attempt_dir / "probe_summary.json"
    a_csv = attempt_dir / "probe_A.csv"
    b_csv = attempt_dir / "probe_B.csv"
    if not (summary_p.is_file() and a_csv.is_file() and b_csv.is_file()):
        return {"gate": "G08", "passed": False, "reason": "Missing probe_summary.json or probe_A/B.csv"}

    summary = json.loads(summary_p.read_text(encoding="utf-8"))
    df_a = pd.read_csv(a_csv, float_precision="round_trip")
    df_b = pd.read_csv(b_csv, float_precision="round_trip")

    if not np.array_equal(df_a["synth_id"].to_numpy(dtype=np.int64), df_b["synth_id"].to_numpy(dtype=np.int64)):
        return {"gate": "G08", "passed": False, "reason": "Probe synth_id ordering mismatch"}
    pa = df_a["y_pred"].to_numpy(dtype=np.float64)
    pb = df_b["y_pred"].to_numpy(dtype=np.float64)
    if not (len(pa) == 64 and np.all(np.isfinite(pa)) and np.all(np.isfinite(pb))):
        return {"gate": "G08", "passed": False, "reason": "Non-finite or wrong-length probe predictions"}

    diff = pb - pa
    adiff = np.abs(diff)
    max_abs = float(np.max(adiff))

    checks = {
        "artifact_sha256_match": summary.get("artifact_sha256") == expected_artifact_sha256,
        "load_a_params_63169": int(summary.get("load_a_trainable_params", 0)) == 63169,
        "load_b_params_63169": int(summary.get("load_b_trainable_params", 0)) == 63169,
        "pooling_buffer_verified": bool(summary.get("pooling_buffer_verified", False)),
        "standardizer_verified": bool(summary.get("standardizer_verified", False)),
        "load_a_equals_load_b_fingerprint": bool(
            summary.get("load_a_fingerprint")
            and summary.get("load_a_fingerprint") == summary.get("load_b_fingerprint")
        ),
        "loads_count_2": int(summary.get("loads_completed", 0)) == 2,
        "probe_calls_2": int(summary.get("probe_calls_completed", 0)) == 2,
        "load_b_kept_alive": bool(summary.get("load_b_kept_alive", False)),
        "max_abs_diff_le_tol": bool(max_abs <= tolerance_um),
    }
    passed = all(checks.values())
    return {
        "gate": "G08",
        "model_id": "HY03_SINGLE_RAW",
        "passed": passed,
        "tolerance_um": float(tolerance_um),
        "max_abs_diff_um": max_abs,
        "mean_abs_diff_um": float(np.mean(adiff)),
        "median_abs_diff_um": float(np.median(adiff)),
        "pairwise_rmse_um": float(np.sqrt(np.mean(diff ** 2))),
        "p95_abs_diff_um": float(np.percentile(adiff, 95)),
        "p99_abs_diff_um": float(np.percentile(adiff, 99)),
        "exact_equal_count": int(np.sum(adiff == 0.0)),
        "above_threshold_count": int(np.sum(adiff > tolerance_um)),
        "probe_count": int(len(pa)),
        "units": "um",
        "checks": checks,
        "probe_a_sha256": sha256_file(a_csv),
        "probe_b_sha256": sha256_file(b_csv),
    }


def make_g08_continuation_token(
    *,
    run_id: str,
    attempt_id: str,
    pipeline_id: str,
    fold_id: int,
    artifact_sha256: str,
    load_b_id: str,
    load_b_fingerprint: str,
    probe_input_hash: str,
    probe_a_hash: str,
    probe_b_hash: str,
    verification_result_hash: str,
    numerical_contract_hash: str,
    decision: str,
) -> Dict[str, Any]:
    payload = {
        "run_id": run_id,
        "attempt_id": attempt_id,
        "pipeline_id": pipeline_id,
        "fold_id": int(fold_id),
        "original_artifact_sha256": artifact_sha256,
        "designated_load_b_id": load_b_id,
        "load_b_fitted_state_fingerprint": load_b_fingerprint,
        "probe_input_hash": probe_input_hash,
        "probe_a_hash": probe_a_hash,
        "probe_b_hash": probe_b_hash,
        "independent_verification_result_hash": verification_result_hash,
        "numerical_contract_hash": numerical_contract_hash,
        "authorized_next_state": "SCIENTIFIC_INFERENCE" if decision == "PROCEED" else "FAILED_G08",
        "decision": decision,
    }
    payload["token_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload


def build_evidence_driven_g01_g16(
    *,
    slot_id: str,
    auth_verified: bool,
    worker_id_verified: bool,
    source_manifest_verified: bool,
    hist_fit_verified: bool,
    au04_verified: bool,
    artifact_std_verified: bool,
    loads_ok: bool,
    g08_res: Dict[str, Any],
    eval_identity_ok: bool,
    keys_order_ok: bool,
    cond_17_ok: bool,
    finite_raw_ok: bool,
    nonneg_clip_ok: bool,
    manwidth_units_ok: bool,
    budget_ok: bool,
    precommit_phase_only: bool = True,
    tx_sha256: str = "",
    pub_sha256: str = "",
    acc_sha256: str = "",
) -> List[Dict[str, Any]]:
    """Build G01-G16 crosswalk with zero hard-coded True flags; G16 reflects precommit vs postcommit phase."""
    g16_ok = (precommit_phase_only and auth_verified and bool(g08_res.get("passed")) and finite_raw_ok and budget_ok) or (
        (not precommit_phase_only) and bool(tx_sha256) and bool(pub_sha256) and bool(acc_sha256)
    )
    g16_status = "PRECOMMIT_ELIGIBLE" if precommit_phase_only else ("FINALIZATION_VERIFIED" if g16_ok else "FAILED_POSTCOMMIT")
    rows = [
        ("G01", "Researcher D-027 authorization", auth_verified, "M08B1R_RESEARCHER_AUTHORIZATION.md"),
        ("G02", "Recovery slot & worker identity", worker_id_verified, "worker_spec.json"),
        ("G03", "Frozen procedure & preexecution source", source_manifest_verified, "M08B1R_PREEXECUTION_SOURCE_MANIFEST.json"),
        ("G04", "Historical fitting membership", hist_fit_verified, "M08B1R_HISTORICAL_TRAINING_EVIDENCE_REGISTER.csv"),
        ("G05", "Historical RP00 & AU04 identity", au04_verified, "M08B1R_HISTORICAL_AU04_IDENTITY_REGISTER.csv"),
        ("G06", "Artifact & target-standardizer identity", artifact_std_verified, "M08B1R_HY03_ARTIFACT_INVENTORY.csv"),
        ("G07", "Two native artifact loads completed", loads_ok, "probe_summary.json"),
        ("G08", "Prospective Load A vs B <= 1e-5 um", bool(g08_res.get("passed")), "g08_verification.json"),
        ("G09", "Canonical 5-fold evaluation identity", eval_identity_ok, "M08B1R_EVALUATION_IDENTITY_REGISTER.csv"),
        ("G10", "Exact held-out ordering & schema keys", keys_order_ok, "inference_summary.json"),
        ("G11", "Complete 17-condition coverage", cond_17_ok, "inference_summary.json"),
        ("G12", "Finite raw predictions", finite_raw_ok, "scoring_summary.json"),
        ("G13", "Exact nonnegative clipping", nonneg_clip_ok, "scoring_summary.json"),
        ("G14", "Original MANwidth & um units", manwidth_units_ok, "scoring_summary.json"),
        ("G15", "Resource & complete-attempt budget", budget_ok, "resource_evidence.json"),
        ("G16", f"Transaction & finalization ({g16_status})", g16_ok, acc_sha256 or "PRECOMMIT_PENDING_TX"),
    ]
    return [{"slot_id": slot_id, "gate_id": gid, "description": desc, "passed": bool(ok), "evidence_ref": ref} for gid, desc, ok, ref in rows]
