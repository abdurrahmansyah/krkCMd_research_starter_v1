"""M08C Marginal 95% and 7-endpoint Bonferroni-adjusted percentile intervals."""

from __future__ import annotations

from typing import Any
import numpy as np

QUANTILE_METHOD = "linear"
ALPHA_FAMILY = 0.05
N_ENDPOINTS = 7


def classify_interval_direction(lo: float, hi: float) -> str:
    if not (np.isfinite(lo) and np.isfinite(hi)):
        return "UNAVAILABLE"
    if hi < 0.0:
        return "ENTIRELY_BELOW_ZERO"
    if lo > 0.0:
        return "ENTIRELY_ABOVE_ZERO"
    return "INCLUDES_ZERO"


def compute_intervals(values: np.ndarray, valid_mask: np.ndarray, include_bonferroni: bool) -> dict[str, Any]:
    v = np.asarray(values, dtype=np.float64)[np.asarray(valid_mask, dtype=bool)]
    n_valid = int(len(v))
    n_invalid = int(len(values) - n_valid)
    if n_valid == 0:
        return {"n_valid": 0, "n_invalid": n_invalid, "boot_mean": None, "boot_median": None, "boot_sd": None,
                "marg_lo": None, "marg_hi": None, "marg_dir": "UNAVAILABLE",
                "bonf_lo": None, "bonf_hi": None, "bonf_dir": "UNAVAILABLE"}

    marg_lo, marg_hi = np.quantile(v, [0.025, 0.975], method=QUANTILE_METHOD)
    res = {
        "n_valid": n_valid,
        "n_invalid": n_invalid,
        "boot_mean": float(np.mean(v)),
        "boot_median": float(np.median(v)),
        "boot_sd": float(np.std(v, ddof=1)),
        "marg_lo": float(marg_lo),
        "marg_hi": float(marg_hi),
        "marg_dir": classify_interval_direction(float(marg_lo), float(marg_hi)),
    }
    if include_bonferroni:
        q_lo = ALPHA_FAMILY / (2.0 * N_ENDPOINTS)
        q_hi = 1.0 - q_lo
        bonf_lo, bonf_hi = np.quantile(v, [q_lo, q_hi], method=QUANTILE_METHOD)
        res["bonf_lo"] = float(bonf_lo)
        res["bonf_hi"] = float(bonf_hi)
        res["bonf_dir"] = classify_interval_direction(float(bonf_lo), float(bonf_hi))
    else:
        res["bonf_lo"] = None
        res["bonf_hi"] = None
        res["bonf_dir"] = "NOT_APPLICABLE"
    return res
