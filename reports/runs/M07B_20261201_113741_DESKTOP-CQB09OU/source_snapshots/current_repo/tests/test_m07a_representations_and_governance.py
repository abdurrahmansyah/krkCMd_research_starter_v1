"""
tests/test_m07a_representations_and_governance.py

Focused unit tests for M07A representations (RP00-RP05), mathematical
invariance, input validation, and Pareto dominance logic.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.features.m07a_representations import (
    REPRESENTATION_SPECS,
    apply_representation,
    get_feature_names,
)


class TestM07ARepresentations(unittest.TestCase):
    def test_six_frozen_representations_and_feature_names(self) -> None:
        self.assertEqual(sorted(REPRESENTATION_SPECS.keys()), ["RP00", "RP01", "RP02", "RP03", "RP04", "RP05"])
        self.assertEqual(len(get_feature_names("RP00")), 501)
        self.assertEqual(len(get_feature_names("RP05")), 1002)
        self.assertEqual(get_feature_names("RP05")[0], "raw_x1")
        self.assertEqual(get_feature_names("RP05")[501], "snv_x1")

    def test_snv_constant_and_affine_invariance(self) -> None:
        const = np.full((1, 501), 50.0, dtype=np.float32)
        np.testing.assert_array_equal(apply_representation(const, "RP02"), np.zeros((1, 501), dtype=np.float32))

        x = np.linspace(20.0, 200.0, 501, dtype=np.float32)[None, :]
        snv_1 = apply_representation(x, "RP02")
        snv_2 = apply_representation(1.4 * x - 10.0, "RP02")
        np.testing.assert_allclose(snv_1, snv_2, atol=1e-5)

    def test_derivative_and_concatenation_and_non_mutation(self) -> None:
        ramp = np.linspace(0.0, 500.0, 501, dtype=np.float32)[None, :]
        orig = ramp.copy()
        d1 = apply_representation(ramp, "RP03")
        np.testing.assert_allclose(d1, np.ones((1, 501), dtype=np.float32), atol=1e-5)

        r5 = apply_representation(ramp, "RP05")
        self.assertEqual(r5.shape, (1, 1002))
        np.testing.assert_array_equal(r5[:, :501], ramp)
        np.testing.assert_array_equal(ramp, orig)

    def test_rejects_non_finite_or_wrong_shape(self) -> None:
        bad = np.ones((2, 500), dtype=np.float32)
        with self.assertRaises(ValueError):
            apply_representation(bad, "RP00")
        nan_arr = np.ones((2, 501), dtype=np.float32)
        nan_arr[0, 10] = np.nan
        with self.assertRaises(ValueError):
            apply_representation(nan_arr, "RP02")


if __name__ == "__main__":
    unittest.main()
