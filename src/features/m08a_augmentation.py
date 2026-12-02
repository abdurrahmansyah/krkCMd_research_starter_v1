"""
src/features/m08a_augmentation.py

Fresh fold-local training-only photometric augmentation (AU04) for M08A (Protocol B).
Uses isolated namespace 80023: PCG64 + SeedSequence([42, 80023, fold_id, policy_idx, component_idx]),
float64 arithmetic, and single final [0.0, 255.0] clipping.
"""

from __future__ import annotations

from typing import Tuple
import numpy as np
import pandas as pd

from src.features.m07b_augmentation import COMPONENT_INDEX, POLICY_INDEX

BASE_SEED = 42
M08A_AUG_NAMESPACE = 80023


def _make_m08a_rng(fold_id: int, policy_code: str, component_name: str) -> np.random.Generator:
    p_idx = POLICY_INDEX[policy_code]
    c_idx = COMPONENT_INDEX[component_name]
    ss = np.random.SeedSequence([BASE_SEED, M08A_AUG_NAMESPACE, int(fold_id), p_idx, c_idx])
    return np.random.Generator(np.random.PCG64(ss))


def generate_m08a_augmented_profiles(
    X_clean: np.ndarray,
    *,
    fold_id: int,
    policy_code: str = "AU04",
) -> Tuple[np.ndarray, pd.DataFrame]:
    if policy_code not in {"AU01", "AU02", "AU03", "AU04"}:
        raise ValueError(f"Unsupported augmentation policy: {policy_code}")
    arr = np.asarray(X_clean)
    if arr.ndim != 2 or arr.shape[1] != 501 or arr.shape[0] == 0:
        raise ValueError(f"Expected (N, 501) non-empty array, got {arr.shape}")
    if not np.isfinite(arr).all():
        raise ValueError("Non-finite values in clean fitting profiles.")

    n = arr.shape[0]
    x64 = np.asarray(arr, dtype=np.float64)
    a = np.ones((n, 1), dtype=np.float64)
    b = np.zeros((n, 1), dtype=np.float64)
    sigma = np.zeros((n, 1), dtype=np.float64)
    noise = np.zeros_like(x64, dtype=np.float64)

    if policy_code in {"AU01", "AU04"}:
        b = _make_m08a_rng(fold_id, policy_code, "brightness").uniform(-40.0, 40.0, size=(n, 1))
    if policy_code in {"AU02", "AU04"}:
        a = _make_m08a_rng(fold_id, policy_code, "contrast").uniform(0.6, 1.4, size=(n, 1))
    if policy_code in {"AU03", "AU04"}:
        sigma = _make_m08a_rng(fold_id, policy_code, "sigma").uniform(0.0, 10.0, size=(n, 1))
        z = _make_m08a_rng(fold_id, policy_code, "gaussian_noise").normal(0.0, 1.0, size=x64.shape)
        noise = sigma * z

    mu = np.mean(x64, axis=1, keepdims=True)
    raw_aug = mu + a * (x64 - mu) + b + noise
    pre_lo = (raw_aug < 0.0).sum(axis=1)
    pre_hi = (raw_aug > 255.0).sum(axis=1)
    clipped = np.clip(raw_aug, 0.0, 255.0).astype(np.float32)

    params_df = pd.DataFrame({
        "a_contrast": a[:, 0],
        "b_brightness": b[:, 0],
        "sigma_noise": sigma[:, 0],
        "preclip_below_0_count": pre_lo.astype(int),
        "preclip_above_255_count": pre_hi.astype(int),
    })
    return clipped, params_df
