"""M08B2 Evidence-Driven G01-G16 Crosswalk, Numerical Readiness & Cryptographic G08 Token."""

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


def _pair_metrics(df1: pd.DataFrame, df2: pd.DataFrame, *, tol: float, label: str) -> Dict[str, Any]:
    if not np.array_equal(df1["synth_id"].to_numpy(dtype=np.int64), df2["synth_id"].to_numpy(dtype=np.int64)):
        return {"pair": label, "passed": False, "reason": "Probe synth_id ordering mismatch"}
    p1 = df1["y_pred"].to_numpy(dtype=np.float64)
    p2 = df2["y_pred"].to_numpy(dtype=np.float64)
    if not (len(p1) == 64 and np.all(np.isfinite(p1)) and np.all(np.isfinite(p2))):
        return {"pair": label, "passed": False, "reason": "Non-finite or wrong-length probe predictions"}
    diff = p2 - p1
    adiff = np.abs(diff)
    max_abs = float(np.max(adiff))
    return {
        "pair": label, "passed": bool(max_abs <= tol), "tolerance_um": float(tol),
        "max_abs_diff_um": max_abs, "mean_abs_diff_um": float(np.mean(adiff)),
        "median_abs_diff_um": float(np.median(adiff)), "pairwise_rmse_um": float(np.sqrt(np.mean(diff ** 2))),
        "p95_abs_diff_um": float(np.percentile(adiff, 95)), "p99_abs_diff_um": float(np.percentile(adiff, 99)),
        "exact_equal_count": int(np.sum(adiff == 0.0)), "above_threshold_count": int(np.sum(adiff > tol)),
        "units": "um",
    }


def verify_g08_non_fm03(attempt_dir: Path, *, model_id: str, tolerance_um: float) -> Dict[str, Any]:
    summary_p = attempt_dir / "probe_summary.json"
    orig_csv = attempt_dir / "probe_orig.csv"
    rel_csv = attempt_dir / "probe_reload.csv"
    if not (summary_p.is_file() and orig_csv.is_file() and rel_csv.is_file()):
        return {"gate": "G08", "model_id": model_id, "passed": False, "reason": "Missing probe_summary or probe_orig/reload.csv"}
    summary = json.loads(summary_p.read_text(encoding="utf-8"))
    df_o = pd.read_csv(orig_csv, float_precision="round_trip")
    df_r = pd.read_csv(rel_csv, float_precision="round_trip")
    cmp = _pair_metrics(df_o, df_r, tol=tolerance_um, label="orig_vs_reloaded")

    extra_ok = True
    if model_id == "HY03_SINGLE_RAW":
        extra_ok = (
            int(summary.get("trainable_params", 0)) == 63169
            and bool(summary.get("pooling_buffer_verified", False))
            and bool(summary.get("standardizer_verified", False))
            and int(summary.get("actual_epochs", 0)) == 50
        )

    passed = bool(cmp["passed"] and extra_ok)
    return {
        "gate": "G08", "model_id": model_id, "passed": passed, "tolerance_um": float(tolerance_um),
        "comparisons": [cmp], "extra_checks_ok": extra_ok,
        "evidence_hashes": {"probe_orig.csv": sha256_file(orig_csv), "probe_reload.csv": sha256_file(rel_csv)},
    }


def verify_g08_fm03(attempt_dir: Path, *, tolerance_um: float, expected_ckpt_sha256: str) -> Dict[str, Any]:
    summary_p = attempt_dir / "probe_summary.json"
    files = {k: attempt_dir / f"probe_{k}.csv" for k in ("A1", "A2", "B1", "B2")}
    if not summary_p.is_file() or not all(p.is_file() for p in files.values()):
        return {"gate": "G08", "model_id": "FM03", "passed": False, "reason": "Missing FM03 A1/A2/B1/B2 probes"}
    summary = json.loads(summary_p.read_text(encoding="utf-8"))
    dfs = {k: pd.read_csv(p, float_precision="round_trip") for k, p in files.items()}
    pairs = [
        _pair_metrics(dfs["A1"], dfs["A2"], tol=tolerance_um, label="A1_vs_A2"),
        _pair_metrics(dfs["B1"], dfs["B2"], tol=tolerance_um, label="B1_vs_B2"),
        _pair_metrics(dfs["A1"], dfs["B1"], tol=tolerance_um, label="A1_vs_B1"),
        _pair_metrics(dfs["A2"], dfs["B2"], tol=tolerance_um, label="A2_vs_B2"),
    ]
    cfg = summary.get("config", {})
    cfg_ok = (
        int(summary.get("context_constructions", 0)) == 2
        and bool(summary.get("context_b_kept_alive", False))
        and summary.get("checkpoint_sha256") == expected_ckpt_sha256
        and cfg.get("use_amp") == "auto" and cfg.get("offload_mode") == "cpu"
        and int(cfg.get("batch_size", 0)) == 1 and int(cfg.get("n_estimators", 0)) == 16
        and cfg.get("use_fa3") is False and int(cfg.get("random_state", -1)) == 42
        and cfg.get("allow_auto_download") is False and str(summary.get("device", "")).startswith("cuda")
    )
    passed = cfg_ok and all(p["passed"] for p in pairs)
    return {
        "gate": "G08", "model_id": "FM03", "passed": passed, "config_verified": cfg_ok,
        "tolerance_um": float(tolerance_um), "comparisons": pairs,
        "evidence_hashes": {f"probe_{k}.csv": sha256_file(p) for k, p in files.items()},
    }


def make_g08_continuation_token(
    *,
    run_id: str,
    attempt_id: str,
    pipeline_id: str,
    fold_id: int,
    heldout_series: str,
    model_or_context_id: str,
    probe_input_hash: str,
    probe_output_hashes: Dict[str, str],
    verification_result_hash: str,
    tolerance_um: float,
    contract_hash: str,
    decision: str,
) -> Dict[str, Any]:
    payload = {
        "run_id": run_id, "attempt_id": attempt_id, "pipeline_id": pipeline_id,
        "fold_id": int(fold_id), "heldout_series": heldout_series,
        "verified_model_or_context_id": model_or_context_id,
        "probe_input_hash": probe_input_hash, "probe_output_hashes": probe_output_hashes,
        "numerical_verification_hash": verification_result_hash, "approved_tolerance_um": float(tolerance_um),
        "frozen_contract_hash": contract_hash,
        "authorized_next_state": "SCIENTIFIC_INFERENCE" if decision == "PROCEED" else "FAILED_G08",
        "decision": decision,
    }
    payload["token_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload


def build_evidence_driven_g01_g16(
    *,
    slot_id: str,
    auth_ok: bool,
    attempt_id_ok: bool,
    cfg_ok: bool,
    src_ok: bool,
    fit_mem_ok: bool,
    rep_aug_ok: bool,
    fit_xy_ok: bool,
    fit_proc_ok: bool,
    g08_res: Dict[str, Any],
    eval_id_ok: bool,
    keys_order_ok: bool,
    cond_17_ok: bool,
    finite_raw_ok: bool,
    manwidth_units_ok: bool,
    nonneg_clip_ok: bool,
    budget_ok: bool,
    precommit_phase_only: bool = True,
    tx_sha256: str = "",
    pub_sha256: str = "",
    acc_sha256: str = "",
) -> List[Dict[str, Any]]:
    g16_ok = (precommit_phase_only and auth_ok and bool(g08_res.get("passed")) and finite_raw_ok and budget_ok) or (
        (not precommit_phase_only) and bool(tx_sha256) and bool(pub_sha256) and bool(acc_sha256)
    )
    g16_tag = "PRECOMMIT_ELIGIBLE" if precommit_phase_only else ("FINALIZATION_VERIFIED" if g16_ok else "FAILED_POSTCOMMIT")
    rows = [
        ("G01", "Researcher D-028 authorization", auth_ok, "M08B2_RESEARCHER_AUTHORIZATION.md"),
        ("G02", "Attempt, pipeline & LOSO fold identity", attempt_id_ok, "worker_spec.json"),
        ("G03", "Frozen model configuration", cfg_ok, "M08B2_FROZEN_MODEL_CONFIGURATIONS.json"),
        ("G04", "Preexecution source manifest", src_ok, "M08B2_PREEXECUTION_SOURCE_MANIFEST.json"),
        ("G05", "Authorized LOSO fitting membership", fit_mem_ok, "M08B2_LOSO_SERIES_EXCLUSION_AUDIT.csv"),
        ("G06", "Representation, augmentation & X/y hashes", rep_aug_ok and fit_xy_ok, "worker_spec.json"),
        ("G07", "Fitting/context & persistence completed", fit_proc_ok, "probe_summary.json"),
        ("G08", "Prospective numerical readiness", bool(g08_res.get("passed")), "g08_verification.json"),
        ("G09", "Canonical 68-matrix evaluation identity", eval_id_ok, "M08B2_EVALUATION_REPARTITION_REGISTER.csv"),
        ("G10", "Exact prediction keys & ordering", keys_order_ok, "inference_summary.json"),
        ("G11", "Complete 17-condition coverage", cond_17_ok, "inference_summary.json"),
        ("G12", "Finite raw predictions", finite_raw_ok, "scoring_summary.json"),
        ("G13", "Exact MANwidth & um units", manwidth_units_ok, "scoring_summary.json"),
        ("G14", "Exact nonnegative clipping", nonneg_clip_ok, "scoring_summary.json"),
        ("G15", "Resource & complete-attempt budget", budget_ok, "resource_evidence.json"),
        ("G16", f"Atomic acceptance & finalization ({g16_tag})", g16_ok, acc_sha256 or "PRECOMMIT_PENDING_TX"),
    ]
    return [{"slot_id": slot_id, "gate_id": gid, "description": desc, "passed": bool(ok), "evidence_ref": ref} for gid, desc, ok, ref in rows]
