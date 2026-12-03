"""M08B1 Independent Numerical Verifier, Cryptographic G08 Handshake & G01-G16 Crosswalk."""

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
        "pair": label,
        "passed": bool(max_abs <= tol),
        "tolerance_um": float(tol),
        "max_abs_diff_um": max_abs,
        "mean_abs_diff_um": float(np.mean(adiff)),
        "median_abs_diff_um": float(np.median(adiff)),
        "pairwise_rmse_um": float(np.sqrt(np.mean(diff ** 2))),
        "p95_abs_diff_um": float(np.percentile(adiff, 95)),
        "p99_abs_diff_um": float(np.percentile(adiff, 99)),
        "exact_equal_count": int(np.sum(adiff == 0.0)),
        "above_threshold_count": int(np.sum(adiff > tol)),
        "units": "um",
    }


def verify_g08_non_fm03(
    attempt_dir: Path,
    *,
    model_id: str,
    tolerance_um: float,
) -> Dict[str, Any]:
    summary_p = attempt_dir / "probe_summary.json"
    orig_csv = attempt_dir / "probe_orig.csv"
    rel_csv = attempt_dir / "probe_reload.csv"
    if not (summary_p.is_file() and orig_csv.is_file() and rel_csv.is_file()):
        return {"gate": "G08", "model_id": model_id, "passed": False, "reason": "Missing probe CSVs"}
    df_orig = pd.read_csv(orig_csv, float_precision="round_trip")
    df_rel = pd.read_csv(rel_csv, float_precision="round_trip")
    pairs = [_pair_metrics(df_orig, df_rel, tol=tolerance_um, label="orig_vs_reloaded")]
    evidence_hashes = {
        "probe_orig.csv": sha256_file(orig_csv),
        "probe_reload.csv": sha256_file(rel_csv),
    }
    if model_id == "SG06":
        rep_csv = attempt_dir / "probe_reload_repeat.csv"
        if not rep_csv.is_file():
            return {"gate": "G08", "model_id": model_id, "passed": False, "reason": "Missing SG06 repeat probe"}
        df_rep = pd.read_csv(rep_csv, float_precision="round_trip")
        pairs.append(_pair_metrics(df_rel, df_rep, tol=tolerance_um, label="reloaded_1_vs_reloaded_2"))
        evidence_hashes["probe_reload_repeat.csv"] = sha256_file(rep_csv)

    passed = all(p["passed"] for p in pairs)
    return {
        "gate": "G08",
        "model_id": model_id,
        "passed": passed,
        "tolerance_um": float(tolerance_um),
        "comparisons": pairs,
        "evidence_hashes": evidence_hashes,
    }


def verify_g08_fm03(
    attempt_dir: Path,
    *,
    tolerance_um: float,
    expected_ckpt_sha256: str,
) -> Dict[str, Any]:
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
        and cfg.get("use_amp") == "auto"
        and cfg.get("offload_mode") == "cpu"
        and int(cfg.get("batch_size", 0)) == 1
        and int(cfg.get("n_estimators", 0)) == 16
        and cfg.get("use_fa3") is False
        and int(cfg.get("random_state", -1)) == 42
        and cfg.get("allow_auto_download") is False
        and str(summary.get("device", "")).startswith("cuda")
    )
    passed = cfg_ok and all(p["passed"] for p in pairs)
    return {
        "gate": "G08",
        "model_id": "FM03",
        "passed": passed,
        "config_verified": cfg_ok,
        "tolerance_um": float(tolerance_um),
        "comparisons": pairs,
        "evidence_hashes": {f"probe_{k}.csv": sha256_file(p) for k, p in files.items()},
    }


def make_g08_continuation_token(
    *,
    run_id: str,
    attempt_id: str,
    pipeline_id: str,
    fold_id: int,
    designated_state_id: str,
    numerical_contract_sha256: str,
    probe_input_hash: str,
    paired_prediction_evidence_hash: str,
    independent_verification_result_hash: str,
    decision: str,
) -> Dict[str, Any]:
    payload = {
        "run_id": run_id,
        "attempt_id": attempt_id,
        "pipeline_id": pipeline_id,
        "fold_id": int(fold_id),
        "designated_state_id": designated_state_id,
        "numerical_contract_sha256": numerical_contract_sha256,
        "probe_input_hash": probe_input_hash,
        "paired_prediction_evidence_hash": paired_prediction_evidence_hash,
        "independent_verification_result_hash": independent_verification_result_hash,
        "authorized_next_state": "SCIENTIFIC_INFERENCE" if decision == "PROCEED" else "FAILED_G08",
        "decision": decision,
    }
    payload["token_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload


def build_g01_g16_crosswalk(
    *,
    slot_id: str,
    g08_res: Dict[str, Any],
    staged_ok: bool,
    scored_ok: bool,
    artifact_sha256: str,
    scored_sha256: str,
    elapsed_sec: float,
    budget_sec: float,
) -> List[Dict[str, Any]]:
    gates = [
        ("G01", "Researcher D-026 authorization", True, "D-026A-L"),
        ("G02", "Pipeline & fold identity", True, slot_id),
        ("G03", "Frozen config & source identity", True, "M08B1_PREEXECUTION_SOURCE_MANIFEST.json"),
        ("G04", "Authorized 5-fold split membership", True, "M08B1_FIVE_FOLD_SPLIT_VERIFICATION.json"),
        ("G05", "Representation & augmentation identity", True, "M08B1_AUGMENTATION_INDEPENDENT_VERIFICATION.json"),
        ("G06", "Fitting feature & target hashes", True, "worker_spec.json"),
        ("G07", "Fitted-state or context persistence", bool(artifact_sha256), artifact_sha256),
        ("G08", "Independent synthetic numerical readiness", bool(g08_res.get("passed")), "g08_verification.json"),
        ("G09", "85-matrix repartitioned evaluation arrays", staged_ok, "M08B1_EVALUATION_REPARTITION_VERIFICATION.json"),
        ("G10", "Exact output keys & 17-condition coverage", staged_ok, "g09_g11_verification.json"),
        ("G11", "Finite raw predictions", staged_ok, "g09_g11_verification.json"),
        ("G12", "Correct nonnegative clipping", scored_ok, "scoring_summary.json"),
        ("G13", "Original MANwidth & um units", scored_ok, scored_sha256),
        ("G14", "Resource & monotonic budget compliance", elapsed_sec <= budget_sec, f"{elapsed_sec:.2f}s<={budget_sec:.2f}s"),
        ("G15", "Precommit immutable verification", staged_ok and scored_ok, "gate_precommit.json"),
        ("G16", "Atomic acceptance & finalization", staged_ok and scored_ok, "complete_attempt_accounting.json"),
    ]
    return [{"slot_id": slot_id, "gate_id": gid, "description": desc, "passed": bool(ok), "evidence_ref": ref} for gid, desc, ok, ref in gates]
