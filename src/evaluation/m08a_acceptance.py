"""Evidence-driven 16-point atomic scientific acceptance gate for M08A (D-021G)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

from src.evaluation.m06_data_and_perturbations import array_sha256

REQUIRED_17_CONDITIONS = {
    "CLEAN",
    "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40",
    "P09_bright_p40", "P10_contrast_06", "P11_gamma_07", "P12_gamma_15",
    "P13_illum_grad_20", "P14_impulse_002", "P15_downsample_4", "P16_combined",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_json(path: Optional[Path]) -> Optional[Dict[str, Any]]:
    if path is None or not Path(path).is_file():
        return None
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None


def evaluate_16_point_evidence(
    *,
    pipeline_spec: Optional[Dict[str, Any]],
    fold_id: int,
    attempt_id: str,
    ledger_slot: Optional[Dict[str, Any]],
    train_worker_json: Optional[Path],
    train_runner_json: Optional[Path],
    inf_worker_json: Optional[Path],
    inf_runner_json: Optional[Path],
    artifact_path: Optional[Path],
    reload_probe_csv: Optional[Path],
    predictions_parquet: Optional[Path],
    eval_matrix_register_df: pd.DataFrame,
    expected_fit_pop_hash: str,
    expected_fit_rows: int,
    expected_val_ids_sha256: str,
    expected_y_val_sha256: str,
    expected_val_rows: int,
    atomic_commit_ok: bool,
    reload_tolerance_um: float = 1e-5,
) -> Dict[str, Any]:
    """Evaluate all 16 gates strictly from disk/ledger evidence without hard-coded flags."""
    gates: List[Dict[str, Any]] = []

    def add(gid: str, ok: bool, reason: str = "") -> None:
        gates.append({"gate_id": gid, "passed": bool(ok), "reason": "OK" if ok else reason})

    # G01 Authorization
    g01_ok = (
        pipeline_spec is not None
        and fold_id in {0, 1, 2}
        and bool(pipeline_spec.get("eligible", True))
    )
    add("G01_AUTHORIZATION", g01_ok, "Unauthorized or ineligible pipeline/fold")

    # G02 Attempt identity & durable ledger slot
    g02_ok = (
        attempt_id == "attempt_001"
        and ledger_slot is not None
        and ledger_slot.get("attempt_id") == "attempt_001"
        and ledger_slot.get("state") == "EVALUATING"
        and int(ledger_slot.get("accepted", 1)) == 0
    )
    add("G02_ATTEMPT_IDENTITY", g02_ok, "Invalid attempt_id or missing/invalid EVALUATING ledger slot")

    # G03 Worker evidence
    tw = _load_json(train_worker_json)
    iw = _load_json(inf_worker_json)
    g03_ok = (
        tw is not None
        and iw is not None
        and tw.get("status") == "COMPLETE"
        and iw.get("status") == "COMPLETE"
    )
    add("G03_WORKER_EVIDENCE", g03_ok, "Missing or incomplete train/inference worker JSON")

    # G04 Runner evidence
    tr = _load_json(train_runner_json)
    ir = _load_json(inf_runner_json)
    g04_ok = (
        tr is not None
        and ir is not None
        and tr.get("returncode") == 0
        and ir.get("returncode") == 0
    )
    add("G04_RUNNER_EVIDENCE", g04_ok, "Missing runner JSON or nonzero returncode")

    # G05 Watchdog evidence
    g05_ok = (
        tr is not None
        and ir is not None
        and tr.get("timed_out") is False
        and ir.get("timed_out") is False
        and tr.get("suspend_detected") is False
        and ir.get("suspend_detected") is False
        and tr.get("violation_reason") is None
        and ir.get("violation_reason") is None
    )
    add("G05_WATCHDOG_EVIDENCE", g05_ok, "Watchdog missing, timed out, suspended, or resource violation")

    # G06 Fitted artifact
    art_exists = artifact_path is not None and Path(artifact_path).is_file() and Path(artifact_path).stat().st_size > 0
    art_sha = sha256_file(Path(artifact_path)) if art_exists else None
    g06_ok = (
        art_exists
        and tw is not None
        and iw is not None
        and art_sha == tw.get("artifact_sha256")
        and art_sha == iw.get("artifact_sha256")
        and bool(tw.get("artifact_has_fitted_state", False))
    )
    add("G06_FITTED_ARTIFACT", g06_ok, "Missing artifact, SHA-256 mismatch, or metadata-only artifact")

    # G07 Scientific identity
    exp_epochs = pipeline_spec.get("epochs") if pipeline_spec else None
    exp_cfg_sha = pipeline_spec.get("config_sha256") if pipeline_spec else None
    exp_dev = str(pipeline_spec.get("expected_device", "")) if pipeline_spec else ""
    actual_dev = str(tw.get("device", "")) if tw else ""
    cpu_fallback = bool(exp_dev.startswith("cuda") and not actual_dev.startswith("cuda"))
    g07_ok = (
        tw is not None
        and pipeline_spec is not None
        and tw.get("config_sha256") == exp_cfg_sha
        and tw.get("fit_pop_hash") == expected_fit_pop_hash
        and int(tw.get("n_fit_rows", -1)) == int(expected_fit_rows)
        and tw.get("heldout_contamination") is False
        and (exp_epochs is None or tw.get("actual_epochs") == exp_epochs)
        and not cpu_fallback
    )
    add("G07_SCIENTIFIC_IDENTITY", g07_ok, "Config, fit population, epochs, contamination, or device mismatch")

    # G08 Reload parity
    probe_ok = False
    if reload_probe_csv is not None and Path(reload_probe_csv).is_file():
        try:
            pdf = pd.read_csv(reload_probe_csv)
            if len(pdf) > 0 and "abs_diff" in pdf.columns and np.isfinite(pdf["abs_diff"]).all():
                probe_ok = float(pdf["abs_diff"].max()) <= float(reload_tolerance_um)
        except Exception:
            probe_ok = False
    g08_ok = (
        probe_ok
        and iw is not None
        and iw.get("reload_artifact_hash_match") is True
        and iw.get("inference_used_reloaded_artifact") is True
        and iw.get("reload_max_diff_um") is not None
        and float(iw["reload_max_diff_um"]) <= float(reload_tolerance_um)
    )
    add("G08_RELOAD_PARITY", g08_ok, "Reload probe missing, hash mismatch, or max diff > tolerance")

    # Load predictions file (.csv.gz or .csv) for G09-G15
    pred_df = None
    if predictions_parquet is not None and Path(predictions_parquet).is_file():
        try:
            pred_df = pd.read_csv(predictions_parquet, float_precision="round_trip")
        except Exception:
            pred_df = None

    # G09 Prediction keys
    expected_total_rows = 17 * int(expected_val_rows)
    if pred_df is not None and len(pred_df) == expected_total_rows:
        dup_count = int(pred_df.duplicated(subset=["pipeline_id", "fold", "condition_id", "source_row_id"]).sum())
        g09_ok = dup_count == 0
    else:
        g09_ok = False
    add("G09_PREDICTION_KEYS", g09_ok, "Missing predictions, wrong row count, or duplicate canonical keys")

    # G10 Held-out identity & G14 Target/units & G15 Nonnegative policy & G13 Numerical validity & G12 Condition coverage
    g10_ok = False
    g11_ok = False
    g12_ok = False
    g13_ok = False
    g14_ok = False
    g15_ok = False

    if pred_df is not None and len(pred_df) > 0:
        conds = set(pred_df["condition_id"].astype(str).unique())
        g12_ok = conds == REQUIRED_17_CONDITIONS

        if "y_pred_raw" in pred_df.columns and "y_pred_nonneg" in pred_df.columns:
            raw_vals = pred_df["y_pred_raw"].to_numpy(dtype=np.float64)
            nn_vals = pred_df["y_pred_nonneg"].to_numpy(dtype=np.float64)
            g13_ok = bool(np.isfinite(raw_vals).all())
            g15_ok = bool(np.isfinite(nn_vals).all() and np.array_equal(nn_vals, np.maximum(0.0, raw_vals)))

        # Check row order / ids / targets per condition
        if g12_ok:
            per_cond_id_ok = True
            per_cond_y_ok = True
            for cid in REQUIRED_17_CONDITIONS:
                sub = pred_df.loc[pred_df["condition_id"] == cid]
                if len(sub) != expected_val_rows:
                    per_cond_id_ok = False
                    break
                ids_arr = np.ascontiguousarray(sub["source_row_id"].to_numpy(dtype=np.int64))
                y_arr = np.ascontiguousarray(sub["y_true"].to_numpy(dtype=np.float64))
                if array_sha256(ids_arr) != expected_val_ids_sha256:
                    per_cond_id_ok = False
                    break
                if array_sha256(y_arr) != expected_y_val_sha256:
                    per_cond_y_ok = False
                    break
            g10_ok = per_cond_id_ok
            g14_ok = per_cond_y_ok and ("units" not in pred_df.columns or set(pred_df["units"].astype(str)) == {"um"})

        # G11 Evaluation matrix hash verification from inference worker
        fold_reg = eval_matrix_register_df.loc[eval_matrix_register_df["fold"] == int(fold_id)]
        expected_hashes = dict(zip(fold_reg["condition_id"], fold_reg["array_sha256"]))
        worker_hashes = (iw or {}).get("eval_matrix_hashes", {})
        worker_dtypes = (iw or {}).get("eval_matrix_dtypes", {})
        g11_ok = (
            len(expected_hashes) == 17
            and all(worker_hashes.get(cid) == h for cid, h in expected_hashes.items())
            and all(worker_dtypes.get(cid) == "float32" for cid in expected_hashes)
        )

    add("G10_HELDOUT_IDENTITY", g10_ok, "Held-out source_row_id membership/order mismatch")
    add("G11_EVALUATION_IDENTITY", g11_ok, "Evaluation matrix array_sha256 or float32 dtype mismatch")
    add("G12_CONDITION_COVERAGE", g12_ok, "Incomplete 17-condition coverage")
    add("G13_NUMERICAL_VALIDITY", g13_ok, "Non-finite raw predictions")
    add("G14_TARGET_AND_UNITS", g14_ok, "MANwidth target hash mismatch or invalid units")
    add("G15_NONNEGATIVE_POLICY", g15_ok, "Nonnegative clipping != max(0, raw)")

    # G16 Atomic acceptance
    all_15 = all(g["passed"] for g in gates)
    add("G16_ATOMIC_ACCEPTANCE", bool(all_15 and atomic_commit_ok), "One or more gates failed or atomic commit interrupted")

    return {
        "accepted": all(g["passed"] for g in gates),
        "passed_count": sum(1 for g in gates if g["passed"]),
        "total_gates": len(gates),
        "gates": gates,
    }
