"""RF03 Versioned Source-Conformance Correction: AED Port V2.

Identifier: RF03_AED_ORIGINAL_PORT_V2 (beneath permanent model ID RF03).
Preserves aed_original_port_v1.py unchanged.
Requires explicit 6-stage stacks ordered by dataset Stage 1..6 (internal 0..5).
Documents unsupported worksheet-boundary accesses explicitly rather than clamping.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass(frozen=True)
class AEDV2Params:
    k: int = 6
    resolution_dpi: int = 6400
    accuracy: float = 5.0
    step: int = 10
    brightness_increment: float = 5.0
    rel_increment_threshold: float = 0.0
    expected_features: int = 501
    output_unit: str = "um"


class UnsupportedWorksheetBoundaryError(RuntimeError):
    """Raised when original VBA logic would access cells outside x1..x501 (cols 7..507)."""


def _eval_stage0_v2(row: np.ndarray, p: AEDV2Params) -> tuple[float, int, int, int]:
    """Evaluate Stage 1 (internal index 0) per CrackWidthAED_VBA.txt."""
    n = len(row)
    min_b = float(np.min(row))
    j = int(np.argmax(row == min_b))

    while True:
        if j - 1 < 0:
            raise UnsupportedWorksheetBoundaryError(f"Left expansion reached col < 7 (index {j - 1})")
        if (float(row[j - 1]) - min_b) > p.accuracy:
            break
        j -= 1
    y_upper = j

    while True:
        if j + 1 >= n:
            raise UnsupportedWorksheetBoundaryError(f"Right expansion reached col > 507 (index {j + 1})")
        if (float(row[j + 1]) - min_b) > p.accuracy:
            break
        j += 1
    y_lower = j

    # Original VBA: delta_upper = Cells(i, y_upper - step - 1) - Cells(i, y_upper - 1); j_upper = y_upper - 1
    if y_upper - p.step - 1 < 0 or y_upper - 1 < 0:
        raise UnsupportedWorksheetBoundaryError(f"Outer-left init out of x1..x501 bounds (y_upper={y_upper})")
    delta_upper = float(row[y_upper - p.step - 1]) - float(row[y_upper - 1])
    j_upper = y_upper - 1
    while not (delta_upper <= p.brightness_increment):
        if j_upper - p.step < 0:
            raise UnsupportedWorksheetBoundaryError(f"Outer-left loop reached worksheet metadata cols (j_upper={j_upper})")
        delta_upper = float(row[j_upper - p.step]) - float(row[j_upper])
        j_upper -= 1
    if j_upper - p.step < 0:
        raise UnsupportedWorksheetBoundaryError(f"Outer-left Max range out of bounds (j_upper={j_upper})")
    extr_upper = float(np.max(row[j_upper - p.step : j_upper + 1]))
    while float(row[j_upper]) != extr_upper:
        j_upper -= 1
        if j_upper < 0:
            raise UnsupportedWorksheetBoundaryError("Outer-left exact max search underflowed")

    # Original VBA: delta_lower = Cells(i, y_lower + step) - Cells(i, y_lower); j_lower = y_lower + 1
    if y_lower + p.step >= n:
        raise UnsupportedWorksheetBoundaryError(f"Outer-right init out of x1..x501 bounds (y_lower={y_lower})")
    delta_lower = float(row[y_lower + p.step]) - float(row[y_lower])
    j_lower = y_lower + 1
    while not (delta_lower <= p.brightness_increment):
        if j_lower + p.step >= n:
            raise UnsupportedWorksheetBoundaryError(f"Outer-right loop reached col > 507 (j_lower={j_lower})")
        delta_lower = float(row[j_lower + p.step]) - float(row[j_lower])
        j_lower += 1
    if j_lower + p.step >= n:
        raise UnsupportedWorksheetBoundaryError(f"Outer-right Max range out of bounds (j_lower={j_lower})")
    extr_lower = float(np.max(row[j_lower : j_lower + p.step + 1]))
    while float(row[j_lower]) != extr_lower:
        j_lower += 1
        if j_lower >= n:
            raise UnsupportedWorksheetBoundaryError("Outer-right exact max search overflowed")

    width_px = int(y_lower - y_upper + 1)
    width_um = float(width_px) * 25.4 / float(p.resolution_dpi) * 1000.0
    return width_um, width_px, j_upper, j_lower


def _eval_followup_v2(row: np.ndarray, stage0_row: np.ndarray, j_upper: int, j_lower: int, p: AEDV2Params) -> tuple[float, int]:
    """Evaluate Stage 2..6 (internal indices 1..5) per CrackWidthAED_VBA.txt."""
    n = len(row)
    half_step = p.step // 2
    lpe = 0
    local_extreme_points: list[float] = []

    for j in range(j_upper, j_lower + 1):
        if j + half_step + 1 >= n:
            raise UnsupportedWorksheetBoundaryError(f"lpe loop out of bounds at j={j}")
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
    # Original VBA: Or j - 2 < j_upper / Or j + 2 > j_lower
    while not ((float(row[j - 1]) - min_inner) > p.accuracy or (j - 2) < j_upper):
        j -= 1
    y_upper_inner = j
    while not ((float(row[j + 1]) - min_inner) > p.accuracy or (j + 2) > j_lower):
        j += 1
    y_lower_inner = j

    max1_upper = float(stage0_row[j_upper])
    max1_lower = float(stage0_row[j_lower])
    max_upper = float(row[j_upper])
    max_lower = float(row[j_lower])
    avg_inner = float(np.mean(sub))

    # Note: In VBA, `local_extreme_points(0) <> Null` always evaluates to Null (falsy)!
    # We preserve that exact VBA Variant/Null semantic here.
    crack_width_0 = False
    if lpe == 0 and float(row[y_upper_inner]) >= max1_upper and float(row[y_lower_inner]) >= max1_lower:
        crack_width_0 = True
    elif lpe == 0 and (float(row[y_upper_inner]) < max1_upper or float(row[y_lower_inner]) < max1_lower) and avg_inner > (max1_upper + max1_lower) / 2.0:
        crack_width_0 = True
    elif lpe >= 1 and local_extreme_points and avg_inner > (max_upper + max_lower) / 2.0 and (max(local_extreme_points) - min(local_extreme_points)) < 100.0:
        crack_width_0 = True

    if crack_width_0:
        return 0.0, 0

    if lpe == 0 and local_extreme_points:
        min_inner = min(local_extreme_points)
    if np.any(sub == min_inner):
        j = j_upper + int(np.argmax(sub == min_inner))
        while not ((float(row[j - 1]) - min_inner) > p.accuracy or (j - 2) < j_upper):
            j -= 1
        y_upper_inner = j
        while not ((float(row[j + 1]) - min_inner) > p.accuracy or (j + 2) > j_lower):
            j += 1
        y_lower_inner = j

    width_px = int(y_lower_inner - y_upper_inner + 1)
    width_um = float(width_px) * 25.4 / float(p.resolution_dpi) * 1000.0
    return width_um, width_px


class AEDOriginalPortV2:
    """Versioned RF03_AED_ORIGINAL_PORT_V2 with explicit 6-stage stack & boundary contracts."""

    adapter_id = "RF03_AED_ORIGINAL_PORT_V2"
    permanent_model_id = "RF03"

    def __init__(self, params: AEDV2Params | None = None) -> None:
        self.params = params or AEDV2Params()
        if self.params.output_unit != "um":
            raise ValueError(f"Invalid output unit: {self.params.output_unit!r}")

    def predict_stacks(self, X: np.ndarray, stages: np.ndarray) -> dict[str, Any]:
        arr = np.asarray(X, dtype=np.float64)
        st = np.asarray(stages, dtype=np.int64)
        if arr.ndim != 2 or arr.shape[1] != self.params.expected_features:
            raise ValueError(f"Expected shape (N, {self.params.expected_features}), got {arr.shape}.")
        if arr.shape[0] % self.params.k != 0:
            raise ValueError(f"Row count {arr.shape[0]} not divisible by k={self.params.k}.")
        if len(st) != arr.shape[0]:
            raise ValueError("Stages length mismatch.")
        if not np.all(np.isfinite(arr)):
            raise FloatingPointError("Non-finite input array.")

        n_stacks = arr.shape[0] // self.params.k
        widths_um = np.full(arr.shape[0], np.nan, dtype=np.float64)
        widths_px = np.full(arr.shape[0], -1, dtype=np.int64)
        statuses = ["OK"] * arr.shape[0]
        unsupported_count = 0

        for s_idx in range(n_stacks):
            sl = slice(s_idx * self.params.k, (s_idx + 1) * self.params.k)
            if not np.array_equal(st[sl], np.array([1, 2, 3, 4, 5, 6], dtype=np.int64)):
                raise ValueError(f"Stack {s_idx} does not have ordered Stage [1..6]: {st[sl].tolist()}")
            base = s_idx * self.params.k
            try:
                w0_um, w0_px, j_upper, j_lower = _eval_stage0_v2(arr[base], self.params)
                widths_um[base] = w0_um
                widths_px[base] = w0_px
                for k_off in range(1, self.params.k):
                    wk_um, wk_px = _eval_followup_v2(arr[base + k_off], arr[base], j_upper, j_lower, self.params)
                    widths_um[base + k_off] = wk_um
                    widths_px[base + k_off] = wk_px
            except UnsupportedWorksheetBoundaryError as exc:
                for k_off in range(self.params.k):
                    statuses[base + k_off] = f"UNSUPPORTED_WORKSHEET_BOUNDARY: {exc}"
                unsupported_count += 1

        return {
            "widths_um": widths_um,
            "widths_px": widths_px,
            "statuses": statuses,
            "unsupported_stacks": unsupported_count,
        }
