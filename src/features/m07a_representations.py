"""
src/features/m07a_representations.py

Frozen controlled brightness-profile representations (RP00-RP05) for M07A.
All transformations operate per-profile without label access or input mutation.
"""

from __future__ import annotations

from typing import Any, Dict, List
import numpy as np
from scipy.ndimage import gaussian_filter1d

SNV_EPSILON = 1e-8
GAUSS_SIGMA = 1.0
GAUSS_TRUNCATE = 4.0

REPRESENTATION_SPECS: Dict[str, Dict[str, Any]] = {
    "RP00": {
        "representation_id": "RP00_raw_v1",
        "name": "Raw brightness profile",
        "input_dim": 501,
        "output_dim": 501,
        "formula": "R(x) = x",
    },
    "RP01": {
        "representation_id": "RP01_mean_center_v1",
        "name": "Per-profile mean centering",
        "input_dim": 501,
        "output_dim": 501,
        "formula": "z_i = x_i - mean(x)",
    },
    "RP02": {
        "representation_id": "RP02_snv_v1",
        "name": "Standard Normal Variate",
        "input_dim": 501,
        "output_dim": 501,
        "ddof": 0,
        "epsilon": SNV_EPSILON,
        "formula": "z_i = (x_i - mean(x)) / max(std(x, ddof=0), 1e-8); 0 if std==0",
    },
    "RP03": {
        "representation_id": "RP03_derivative_v1",
        "name": "First spatial derivative",
        "input_dim": 501,
        "output_dim": 501,
        "edge_order": 1,
        "formula": "np.gradient(x, 1.0, axis=1, edge_order=1)",
    },
    "RP04": {
        "representation_id": "RP04_gaussian_derivative_v1",
        "name": "Gaussian-smoothed spatial derivative",
        "input_dim": 501,
        "output_dim": 501,
        "sigma": GAUSS_SIGMA,
        "mode": "nearest",
        "truncate": GAUSS_TRUNCATE,
        "order": 0,
        "formula": "derivative(gaussian_filter1d(x, sigma=1.0, axis=1, mode='nearest', truncate=4.0, order=0))",
    },
    "RP05": {
        "representation_id": "RP05_raw_snv_concat_v1",
        "name": "Raw + SNV concatenation",
        "input_dim": 501,
        "output_dim": 1002,
        "formula": "concat([RP00(x), RP02(x)], axis=1)",
    },
}


def validate_profile_matrix(X: np.ndarray) -> np.ndarray:
    arr = np.asarray(X)
    if arr.ndim != 2 or arr.shape[1] != 501:
        raise ValueError(f"Expected 2D array with 501 features, got shape {arr.shape}")
    if arr.shape[0] == 0:
        raise ValueError("Empty profile matrix is not allowed.")
    if not np.isfinite(arr).all():
        raise ValueError("Non-finite values detected in brightness profile matrix.")
    return arr


def get_feature_names(rep_code: str) -> List[str]:
    if rep_code not in REPRESENTATION_SPECS:
        raise ValueError(f"Unknown representation code: {rep_code}")
    if rep_code == "RP05":
        return [f"raw_x{i}" for i in range(1, 502)] + [f"snv_x{i}" for i in range(1, 502)]
    prefix = rep_code.lower()
    return [f"{prefix}_x{i}" for i in range(1, 502)]


def apply_representation(X: np.ndarray, rep_code: str) -> np.ndarray:
    arr = validate_profile_matrix(X)
    if rep_code == "RP00":
        return np.array(arr, dtype=np.float32, copy=True)

    x64 = np.asarray(arr, dtype=np.float64)
    if rep_code == "RP01":
        mu = np.mean(x64, axis=1, keepdims=True)
        return (x64 - mu).astype(np.float32)

    if rep_code == "RP02":
        mu = np.mean(x64, axis=1, keepdims=True)
        sd = np.std(x64, axis=1, ddof=0, keepdims=True)
        out = np.zeros_like(x64, dtype=np.float64)
        nonzero = (sd[:, 0] > 0.0)
        if np.any(nonzero):
            denom = np.maximum(sd[nonzero], SNV_EPSILON)
            out[nonzero] = (x64[nonzero] - mu[nonzero]) / denom
        return out.astype(np.float32)

    if rep_code == "RP03":
        return np.gradient(x64, 1.0, axis=1, edge_order=1).astype(np.float32)

    if rep_code == "RP04":
        smoothed = gaussian_filter1d(
            x64, sigma=GAUSS_SIGMA, axis=1, mode="nearest", truncate=GAUSS_TRUNCATE, order=0
        )
        return np.gradient(smoothed, 1.0, axis=1, edge_order=1).astype(np.float32)

    if rep_code == "RP05":
        raw_blk = np.array(arr, dtype=np.float32, copy=True)
        snv_blk = apply_representation(arr, "RP02")
        return np.concatenate([raw_blk, snv_blk], axis=1).astype(np.float32)

    raise ValueError(f"Unsupported representation code: {rep_code}")
