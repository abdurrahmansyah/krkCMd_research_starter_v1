"""RF04 Read-Only Compatibility & Runtime Verification Adapter: CrackWidthDLM_Matlab.m + krknet.mat.

Identifier: RF04_DLM_ORIGINAL_COMPAT_V1 (beneath permanent model ID RF04).
Status: BLOCKED_MATLAB_RUNTIME when MATLAB / Deep Learning Toolbox is unavailable.
Never fabricates weights or substitutes RF05.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
from typing import Any

import numpy as np

EXPECTED_KRKNET_SHA256 = "bb48f7b5d7dc26882ec54df307668287c079439e46f99f67e1c9d0b1a4f7e4d1"


class DLMOriginalCompatV1:
    adapter_id = "RF04_DLM_ORIGINAL_COMPAT_V1"
    permanent_model_id = "RF04"
    pi2mi = 1000.0 * 25.4 / 6400.0

    def __init__(self, mat_path: Path, expected_sha256: str | None = None, output_unit: str = "um") -> None:
        if output_unit != "um":
            raise ValueError(f"Invalid output unit: {output_unit!r}. Must be 'um'.")
        self.mat_path = Path(mat_path)
        self.expected_sha256 = expected_sha256
        self.output_unit = output_unit

    def inspect_artifact_and_runtime(self) -> dict[str, Any]:
        if not self.mat_path.exists():
            raise FileNotFoundError(f"Missing krknet.mat at {self.mat_path}")
        actual_sha = hashlib.sha256(self.mat_path.read_bytes()).hexdigest()
        if self.expected_sha256 is not None and actual_sha != self.expected_sha256:
            raise ValueError(f"Artifact SHA-256 mismatch: expected {self.expected_sha256}, got {actual_sha}")
        header = self.mat_path.read_bytes()[:64].decode("ascii", errors="replace")
        if "MATLAB 5.0 MAT-file" not in header:
            raise ValueError(f"Invalid MAT-file header: {header!r}")

        matlab_bin = shutil.which("matlab")
        return {
            "adapter_id": self.adapter_id,
            "mat_path": str(self.mat_path),
            "actual_sha256": actual_sha,
            "size_bytes": self.mat_path.stat().st_size,
            "matlab_available": matlab_bin is not None,
            "deep_learning_toolbox_available": False,
            "disposition": "NATIVE_ORIGINAL_SYNTHETIC_READY" if matlab_bin is not None else "BLOCKED_MATLAB_RUNTIME",
        }

    def predict(self, X: np.ndarray) -> np.ndarray:
        arr = np.asarray(X, dtype=np.float64)
        if arr.ndim != 2 or arr.shape[1] != 501:
            raise ValueError(f"Expected shape (N, 501), got {arr.shape}.")
        info = self.inspect_artifact_and_runtime()
        if not info["matlab_available"]:
            raise RuntimeError("BLOCKED_MATLAB_RUNTIME: MATLAB and Deep Learning Toolbox are unavailable on this workstation.")
        raise RuntimeError("BLOCKED_DEEP_LEARNING_TOOLBOX: Native MATLAB predict invocation not authorized.")
