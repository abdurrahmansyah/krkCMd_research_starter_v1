"""Worker-level matrix hash and row-order verification helpers for M07D (D-020D)."""

from __future__ import annotations

import numpy as np

from src.evaluation.m06_data_and_perturbations import array_sha256


def verify_matrix_identity(
    X: np.ndarray,
    actual_ids: np.ndarray,
    *,
    expected_array_sha: str,
    expected_ids: np.ndarray,
    expected_dtype: str = "float32",
    label: str = "matrix",
) -> str:
    """Verify exact dtype, array_sha256, and row-id order at worker boundary (fail closed)."""
    if str(X.dtype) != expected_dtype:
        raise ValueError(f"{label}: dtype mismatch {X.dtype} != {expected_dtype}")
    act_sha = array_sha256(X).upper()
    if act_sha != expected_array_sha.upper():
        raise ValueError(f"{label}: array_sha256 mismatch {act_sha} != {expected_array_sha.upper()}")
    if not np.array_equal(actual_ids, expected_ids):
        raise ValueError(f"{label}: source_row_id exact order mismatch")
    return act_sha
