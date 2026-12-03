"""Frozen M08B1 training-only photometric augmentation (AU01-AU04, namespace 80028, PCG64)."""

from __future__ import annotations

from typing import Any, Dict, Tuple
import numpy as np
import pandas as pd

BASE_SEED = 42
AUG_NAMESPACE = 80028

POLICY_INDEX = {"AU00": 0, "AU01": 1, "AU02": 2, "AU03": 3, "AU04": 4}
COMPONENT_INDEX = {"brightness": 1, "contrast": 2, "sigma": 3, "gaussian_noise": 4}


def _make_rng(fold_id: int, policy_code: str, component_name: str) -> np.random.Generator:
    p_idx = POLICY_INDEX[policy_code]
    c_idx = COMPONENT_INDEX[component_name]
    ss = np.random.SeedSequence([BASE_SEED, AUG_NAMESPACE, int(fold_id), p_idx, c_idx])
    return np.random.Generator(np.random.PCG64(ss))


def generate_augmented_profiles_m08b1(
    X_clean: np.ndarray,
    *,
    fold_id: int,
    policy_code: str,
) -> Tuple[np.ndarray, pd.DataFrame, Dict[str, Any]]:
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
    components_used = []

    if policy_code in {"AU01", "AU04"}:
        b = _make_rng(fold_id, policy_code, "brightness").uniform(-40.0, 40.0, size=(n, 1))
        components_used.append({"component": "brightness", "seed_seq": [BASE_SEED, AUG_NAMESPACE, int(fold_id), POLICY_INDEX[policy_code], 1]})
    if policy_code in {"AU02", "AU04"}:
        a = _make_rng(fold_id, policy_code, "contrast").uniform(0.6, 1.4, size=(n, 1))
        components_used.append({"component": "contrast", "seed_seq": [BASE_SEED, AUG_NAMESPACE, int(fold_id), POLICY_INDEX[policy_code], 2]})
    if policy_code in {"AU03", "AU04"}:
        sigma = _make_rng(fold_id, policy_code, "sigma").uniform(0.0, 10.0, size=(n, 1))
        z = _make_rng(fold_id, policy_code, "gaussian_noise").normal(0.0, 1.0, size=x64.shape)
        noise = sigma * z
        components_used.append({"component": "sigma", "seed_seq": [BASE_SEED, AUG_NAMESPACE, int(fold_id), POLICY_INDEX[policy_code], 3]})
        components_used.append({"component": "gaussian_noise", "seed_seq": [BASE_SEED, AUG_NAMESPACE, int(fold_id), POLICY_INDEX[policy_code], 4]})

    mu = np.mean(x64, axis=1, keepdims=True)
    raw_aug = mu + a * (x64 - mu) + b + noise
    clipped = np.clip(raw_aug, 0.0, 255.0).astype(np.float32)

    params_df = pd.DataFrame({
        "a_contrast": a[:, 0],
        "b_brightness": b[:, 0],
        "sigma_noise": sigma[:, 0],
    })
    rng_meta = {
        "base_seed": BASE_SEED,
        "namespace": AUG_NAMESPACE,
        "fold_id": int(fold_id),
        "policy_code": policy_code,
        "policy_idx": POLICY_INDEX[policy_code],
        "components": components_used,
    }
    return clipped, params_df, rng_meta
