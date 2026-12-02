"""Corrective ordered membership, procedure semantics & G08-before-inference gate helpers (D-024D)."""

from __future__ import annotations

from typing import Any, Dict, Optional
import numpy as np
import pandas as pd


class CorrectiveGateError(RuntimeError):
    """Raised when G08-before-inference, ordered membership, or isolation checks fail."""


def verify_ordered_fitting_membership(
    *,
    fit_ids: np.ndarray,
    expected_fit_ids: np.ndarray,
    eval_ids: np.ndarray,
) -> Dict[str, Any]:
    """Derive heldout_contamination and membership validity from actual ordered arrays (never hard-coded)."""
    fit_arr = np.ascontiguousarray(fit_ids, dtype=np.int64)
    exp_arr = np.ascontiguousarray(expected_fit_ids, dtype=np.int64)
    eval_arr = np.ascontiguousarray(eval_ids, dtype=np.int64)

    overlap = sorted(set(fit_arr.tolist()) & set(eval_arr.tolist()))
    ordered_match = bool(np.array_equal(fit_arr, exp_arr))
    return {
        "ordered_membership_exact": ordered_match,
        "heldout_contamination": len(overlap) > 0,
        "overlap_count": len(overlap),
    }


def build_effective_procedure_record(
    *,
    model_id: str,
    requested_epochs: Optional[int],
    configured_epochs: Optional[int],
    observed_epochs: Optional[int] = None,
    expected_optimizer_updates: Optional[int] = None,
    measured_optimizer_updates: Optional[int] = None,
    fitted_state_present: bool,
) -> Dict[str, Any]:
    """Never populate observed/measured fields from configured maxima."""
    return {
        "model_id": model_id,
        "requested_epochs": requested_epochs,
        "configured_epochs": configured_epochs,
        "observed_epochs": observed_epochs if observed_epochs is not None else "NOT_RECORDED",
        "expected_optimizer_updates": expected_optimizer_updates,
        "measured_optimizer_updates": measured_optimizer_updates if measured_optimizer_updates is not None else "NOT_RECORDED",
        "fitted_state_present": bool(fitted_state_present),
    }


def verify_g08_before_inference(
    *,
    reload_probe_csv_df: pd.DataFrame,
    expected_probe_ids: np.ndarray,
    tolerance_um: float,
) -> float:
    """Enforce G08 reload parity BEFORE launching any scientific held-out inference."""
    if not {"probe_row_id", "y_probe_orig", "y_probe_reload"}.issubset(reload_probe_csv_df.columns):
        raise CorrectiveGateError("Missing required probe columns")
    ids = reload_probe_csv_df["probe_row_id"].to_numpy(dtype=np.int64)
    if not np.array_equal(ids, np.ascontiguousarray(expected_probe_ids, dtype=np.int64)):
        raise CorrectiveGateError("Synthetic probe ID order mismatch")
    y0 = reload_probe_csv_df["y_probe_orig"].to_numpy(dtype=np.float64)
    y1 = reload_probe_csv_df["y_probe_reload"].to_numpy(dtype=np.float64)
    if not (np.isfinite(y0).all() and np.isfinite(y1).all()):
        raise CorrectiveGateError("Non-finite probe prediction")
    recomp_max = float(np.abs(y0 - y1).max())
    if recomp_max > float(tolerance_um):
        raise CorrectiveGateError(f"G08_BEFORE_INFERENCE_BLOCKED: {recomp_max:.6e} > {tolerance_um:.6e}")
    return recomp_max
