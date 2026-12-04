"""RF03 Versioned Faithful Port Candidate: CrackWidthAED_VBA.txt -> Python.

Identifier: RF03_AED_ORIGINAL_PORT_V1 (beneath permanent model ID RF03).
Status: SOURCE_CONFORMANT_PORT_CANDIDATE (native Excel VBA runtime unavailable).
No fitting interface, no tuning, no access to MANwidth.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class AEDParams:
    k: int = 6
    resolution_dpi: int = 6400
    accuracy: float = 5.0
    step: int = 10
    brightness_increment: float = 5.0
    rel_increment_threshold: float = 0.0
    expected_features: int = 501
    output_unit: str = "um"


def _eval_stage0(row: np.ndarray, p: AEDParams) -> tuple[float, int, int]:
    """Evaluate Stage 0 row (0-based indices 0..500) per CrackWidthAED_VBA.txt."""
    n = len(row)
    min_b = float(np.min(row))
    j = int(np.argmax(row == min_b))

    while j > 0 and (float(row[j - 1]) - min_b) <= p.accuracy:
        j -= 1
    y_upper = j

    while j < (n - 1) and (float(row[j + 1]) - min_b) <= p.accuracy:
        j += 1
    y_lower = j

    # Search leftward from y_upper - 1 for outer local maximum j_upper
    j_upper = max(0, y_upper - 1)
    if j_upper - p.step >= 0:
        delta_upper = float(row[j_upper - p.step]) - float(row[j_upper])
        while delta_upper > p.brightness_increment and (j_upper - p.step) > 0:
            j_upper -= 1
            delta_upper = float(row[j_upper - p.step]) - float(row[j_upper])
        lo = max(0, j_upper - p.step)
        extr_upper = float(np.max(row[lo : j_upper + 1]))
        while j_upper > lo and float(row[j_upper]) != extr_upper:
            j_upper -= 1

    # Search rightward from y_lower + 1 for outer local maximum j_lower
    j_lower = min(n - 1, y_lower + 1)
    if j_lower + p.step < n:
        delta_lower = float(row[j_lower + p.step]) - float(row[j_lower])
        while delta_lower > p.brightness_increment and (j_lower + p.step) < (n - 1):
            j_lower += 1
            delta_lower = float(row[j_lower + p.step]) - float(row[j_lower])
        hi = min(n - 1, j_lower + p.step)
        extr_lower = float(np.max(row[j_lower : hi + 1]))
        while j_lower < hi and float(row[j_lower]) != extr_lower:
            j_lower += 1

    width_um = float(y_lower - y_upper + 1) * 25.4 / float(p.resolution_dpi) * 1000.0
    return width_um, j_upper, j_lower


def _eval_followup_stage(row: np.ndarray, stage0_row: np.ndarray, j_upper: int, j_lower: int, p: AEDParams) -> float:
    """Evaluate Stage 1..k-1 row using Stage 0's j_upper and j_lower bounds."""
    n = len(row)
    half_step = p.step // 2
    lpe = 0
    local_extreme_points: list[float] = []

    upper_loop_end = min(j_lower, n - half_step - 2)
    for j in range(j_upper, upper_loop_end + 1):
        prev_lpe = lpe
        d0 = float(row[j + half_step]) - float(row[j])
        d1 = float(row[j + half_step + 1]) - float(row[j + 1])
        if d0 <= 0.0 and d1 > 0.0:
            lpe += 1
            if lpe > prev_lpe:
                local_extreme_points.append(float(np.min(row[j : j + half_step + 1])))
        d2 = float(row[j + half_step]) - float(row[j + 1])
        if d0 >= 0.0 and d2 < 0.0:
            lpe += 1
            if lpe > prev_lpe:
                local_extreme_points.append(float(np.max(row[j : j + half_step + 2])))

    sub = row[j_upper : j_lower + 1]
    min_inner = float(np.min(sub))
    j = j_upper + int(np.argmax(sub == min_inner))
    while (j - 1) >= j_upper and (float(row[j - 1]) - min_inner) <= p.accuracy:
        j -= 1
    y_upper_inner = j
    while (j + 1) <= j_lower and (float(row[j + 1]) - min_inner) <= p.accuracy:
        j += 1
    y_lower_inner = j

    max1_upper = float(stage0_row[j_upper])
    max1_lower = float(stage0_row[j_lower])
    max_upper = float(row[j_upper])
    max_lower = float(row[j_lower])
    avg_inner = float(np.mean(sub))

    crack_width_0 = False
    if lpe == 0 and float(row[y_upper_inner]) >= max1_upper and float(row[y_lower_inner]) >= max1_lower:
        crack_width_0 = True
    elif lpe == 0 and (float(row[y_upper_inner]) < max1_upper or float(row[y_lower_inner]) < max1_lower) and avg_inner > (max1_upper + max1_lower) / 2.0:
        crack_width_0 = True
    elif lpe == 1 and local_extreme_points and float(row[y_upper_inner]) >= max1_upper and float(row[y_lower_inner]) >= max1_lower and local_extreme_points[0] > max1_upper and local_extreme_points[0] > max1_lower:
        crack_width_0 = True
    elif lpe == 1 and local_extreme_points and (float(row[y_upper_inner]) < max1_upper or float(row[y_lower_inner]) >= max1_lower) and local_extreme_points[0] > max_upper and local_extreme_points[0] > max_lower and avg_inner > (max1_upper + max1_lower) / 2.0:
        crack_width_0 = True
    elif lpe >= 1 and local_extreme_points and avg_inner > (max_upper + max_lower) / 2.0 and (max(local_extreme_points) - min(local_extreme_points)) < 100.0:
        crack_width_0 = True

    if crack_width_0:
        return 0.0

    if local_extreme_points and (lpe == 0 or (lpe == 1 and local_extreme_points[0] > max_upper and local_extreme_points[0] > max_lower)):
        min_inner = min(local_extreme_points)
        if np.any(sub == min_inner):
            j = j_upper + int(np.argmax(sub == min_inner))
            while (j - 1) >= j_upper and (float(row[j - 1]) - min_inner) <= p.accuracy:
                j -= 1
            y_upper_inner = j
            while (j + 1) <= j_lower and (float(row[j + 1]) - min_inner) <= p.accuracy:
                j += 1
            y_lower_inner = j

    return float(y_lower_inner - y_upper_inner + 1) * 25.4 / float(p.resolution_dpi) * 1000.0


class AEDOriginalPortV1:
    """Faithful Python port of CrackWidthAED_VBA.txt (RF03)."""

    adapter_id = "RF03_AED_ORIGINAL_PORT_V1"
    permanent_model_id = "RF03"

    def __init__(self, params: AEDParams | None = None) -> None:
        self.params = params or AEDParams()
        if self.params.output_unit != "um":
            raise ValueError(f"Invalid output unit: {self.params.output_unit!r}. Must be 'um'.")

    def predict(self, X: np.ndarray) -> np.ndarray:
        arr = np.asarray(X, dtype=np.float64)
        if arr.ndim != 2 or arr.shape[1] != self.params.expected_features:
            raise ValueError(f"Expected shape (N, {self.params.expected_features}), got {arr.shape}.")
        if not np.all(np.isfinite(arr)):
            raise FloatingPointError("Input array contains non-finite values.")
        if arr.shape[0] % self.params.k != 0:
            raise ValueError(f"Row count {arr.shape[0]} must be divisible by stack size k={self.params.k}.")

        out = np.zeros(arr.shape[0], dtype=np.float64)
        j_upper = 0
        j_lower = self.params.expected_features - 1
        stage0_row = arr[0]
        for i in range(arr.shape[0]):
            if (i % self.params.k) == 0:
                stage0_row = arr[i]
                w, j_upper, j_lower = _eval_stage0(stage0_row, self.params)
                out[i] = w
            else:
                out[i] = _eval_followup_stage(arr[i], stage0_row, j_upper, j_lower, self.params)
        if not np.all(np.isfinite(out)):
            raise FloatingPointError("Non-finite AED prediction output.")
        return out
