"""Input preparation and training-only target standardization for HY03 (D-018F, D-018H)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np

from src.features.m07a_representations import apply_representation
from src.models.hy03_multiscale_cnn import HY03_VARIANT_SPECS


def prepare_hy03_inputs(X_profiles: np.ndarray, variant_id: str) -> Tuple[np.ndarray, ...]:
    """Prepare FP32 [N, 1, 501] tensors from (N, 501) brightness profiles."""
    if variant_id not in HY03_VARIANT_SPECS:
        raise ValueError(f"Unauthorized HY03 variant: {variant_id}")
    arr = np.asarray(X_profiles)
    if arr.ndim != 2 or arr.shape[1] != 501 or arr.shape[0] == 0:
        raise ValueError(f"Expected (N, 501) non-empty profiles, got {arr.shape}")
    if not np.isfinite(arr).all():
        raise ValueError("Non-finite values in input profiles.")

    mode = HY03_VARIANT_SPECS[variant_id]["stream_mode"]
    if mode == "raw":
        x_raw = (np.asarray(arr, dtype=np.float32) / 255.0)[:, None, :]
        return (np.ascontiguousarray(x_raw, dtype=np.float32),)
    if mode == "snv":
        x_snv = apply_representation(arr, "RP02").astype(np.float32)[:, None, :]
        return (np.ascontiguousarray(x_snv, dtype=np.float32),)
    if mode in {"dual_concat", "dual_gated"}:
        x_raw = (np.asarray(arr, dtype=np.float32) / 255.0)[:, None, :]
        x_snv = apply_representation(arr, "RP02").astype(np.float32)[:, None, :]
        return (
            np.ascontiguousarray(x_raw, dtype=np.float32),
            np.ascontiguousarray(x_snv, dtype=np.float32),
        )
    raise ValueError(f"Unsupported mode: {mode}")


@dataclass
class TargetStandardizer:
    """Training-only float64 target standardization with ddof=0 and 1e-8 floor."""

    mu_train: float = 0.0
    std_train: float = 0.0
    scale_train: float = 1.0
    ddof: int = 0
    epsilon: float = 1e-8

    def fit(self, y_train: np.ndarray) -> "TargetStandardizer":
        y64 = np.asarray(y_train, dtype=np.float64).reshape(-1)
        if y64.size == 0 or not np.isfinite(y64).all():
            raise ValueError("Training targets must be non-empty and finite.")
        self.mu_train = float(np.mean(y64))
        self.std_train = float(np.std(y64, ddof=self.ddof))
        self.scale_train = float(max(self.std_train, self.epsilon))
        return self

    def transform(self, y: np.ndarray) -> np.ndarray:
        y64 = np.asarray(y, dtype=np.float64).reshape(-1)
        y_std = ((y64 - self.mu_train) / self.scale_train).astype(np.float32)
        return y_std[:, None]

    def inverse_transform(self, y_pred_std: np.ndarray) -> np.ndarray:
        y_s64 = np.asarray(y_pred_std, dtype=np.float64).reshape(-1)
        return self.mu_train + self.scale_train * y_s64

    def to_dict(self) -> Dict[str, float | int | str]:
        return {
            "mu_train": self.mu_train,
            "std_train": self.std_train,
            "scale_train": self.scale_train,
            "ddof": self.ddof,
            "epsilon": self.epsilon,
            "target_dtype": "float64",
            "output_unit": "um",
        }

    @classmethod
    def from_dict(cls, d: Dict[str, float | int | str]) -> "TargetStandardizer":
        return cls(
            mu_train=float(d["mu_train"]),
            std_train=float(d["std_train"]),
            scale_train=float(d["scale_train"]),
            ddof=int(d.get("ddof", 0)),
            epsilon=float(d.get("epsilon", 1e-8)),
        )
