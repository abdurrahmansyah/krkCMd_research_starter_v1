"""
src/features/m07b_augmentation.py

Frozen training-only photometric augmentation policies (AU00-AU04) for M07B.
Uses PCG64 + SeedSequence([42, 70018, fold_id, policy_idx, component_idx]),
float64 arithmetic, and single final [0.0, 255.0] clipping.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple
import numpy as np
import pandas as pd

BASE_SEED = 42
AUG_NAMESPACE = 70018

POLICY_INDEX = {"AU00": 0, "AU01": 1, "AU02": 2, "AU03": 3, "AU04": 4}
COMPONENT_INDEX = {"brightness": 1, "contrast": 2, "sigma": 3, "gaussian_noise": 4}

AUGMENTATION_SPECS: Dict[str, Dict[str, Any]] = {
    "AU00": {"augmentation_id": "AU00_none_v1", "policy_idx": 0, "description": "No augmentation (inherited M07A)"},
    "AU01": {"augmentation_id": "AU01_brightness_uniform_v1", "policy_idx": 1, "b_range": [-40.0, 40.0]},
    "AU02": {"augmentation_id": "AU02_contrast_uniform_v1", "policy_idx": 2, "a_range": [0.6, 1.4]},
    "AU03": {"augmentation_id": "AU03_gaussian_noise_uniform_sigma_v1", "policy_idx": 3, "sigma_range": [0.0, 10.0]},
    "AU04": {"augmentation_id": "AU04_mixed_photometric_v1", "policy_idx": 4, "a_range": [0.6, 1.4], "b_range": [-40.0, 40.0], "sigma_range": [0.0, 10.0], "order": "contrast->brightness->noise->single_clip"},
}

AUTHORIZED_MATRIX: List[Tuple[str, str, str]] = [
    # ML01: 6 new
    ("ML01", "RP00", "AU04"),
    ("ML01", "RP02", "AU04"),
    ("ML01", "RP05", "AU01"),
    ("ML01", "RP05", "AU02"),
    ("ML01", "RP05", "AU03"),
    ("ML01", "RP05", "AU04"),
    # ML05: 5 new
    ("ML05", "RP00", "AU04"),
    ("ML05", "RP05", "AU01"),
    ("ML05", "RP05", "AU02"),
    ("ML05", "RP05", "AU03"),
    ("ML05", "RP05", "AU04"),
    # DL03: 6 new
    ("DL03", "RP00", "AU04"),
    ("DL03", "RP02", "AU04"),
    ("DL03", "RP05", "AU01"),
    ("DL03", "RP05", "AU02"),
    ("DL03", "RP05", "AU03"),
    ("DL03", "RP05", "AU04"),
]

INHERITED_AU00_PIPELINES: List[Tuple[str, str, str]] = [
    ("ML01", "RP00", "AU00"), ("ML01", "RP02", "AU00"), ("ML01", "RP05", "AU00"),
    ("ML05", "RP00", "AU00"), ("ML05", "RP05", "AU00"),
    ("DL03", "RP00", "AU00"), ("DL03", "RP02", "AU00"), ("DL03", "RP05", "AU00"),
]


def _make_rng(fold_id: int, policy_code: str, component_name: str) -> np.random.Generator:
    p_idx = POLICY_INDEX[policy_code]
    c_idx = COMPONENT_INDEX[component_name]
    ss = np.random.SeedSequence([BASE_SEED, AUG_NAMESPACE, int(fold_id), p_idx, c_idx])
    return np.random.Generator(np.random.PCG64(ss))


def generate_augmented_profiles(
    X_clean: np.ndarray,
    *,
    fold_id: int,
    policy_code: str,
) -> Tuple[np.ndarray, pd.DataFrame]:
    if policy_code not in {"AU01", "AU02", "AU03", "AU04"}:
        raise ValueError(f"Unsupported augmentation policy for generation: {policy_code}")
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
        b = _make_rng(fold_id, policy_code, "brightness").uniform(-40.0, 40.0, size=(n, 1))
    if policy_code in {"AU02", "AU04"}:
        a = _make_rng(fold_id, policy_code, "contrast").uniform(0.6, 1.4, size=(n, 1))
    if policy_code in {"AU03", "AU04"}:
        sigma = _make_rng(fold_id, policy_code, "sigma").uniform(0.0, 10.0, size=(n, 1))
        z = _make_rng(fold_id, policy_code, "gaussian_noise").normal(0.0, 1.0, size=x64.shape)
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
