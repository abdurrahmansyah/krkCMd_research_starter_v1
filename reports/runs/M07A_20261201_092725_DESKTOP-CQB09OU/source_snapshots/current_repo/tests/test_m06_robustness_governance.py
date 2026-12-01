"""
tests/test_m06_robustness_governance.py

Focused synthetic unit tests for M06 governance, semantic config hashing,
artifact readiness rejection, perturbation contracts, and robustness metrics.
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

import numpy as np
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m06_preflight import M06_ROSTER_STATUS, semantic_config_sha256
from src.evaluation.metrics import compute_engineering_tolerances, compute_robustness_summary
from src.features.perturbations import (
    apply_brightness_shift,
    apply_combined_corruption,
    apply_contrast_scale,
    apply_downsample_interp,
    apply_gamma,
    apply_gaussian_noise,
    apply_gaussian_smoothing,
    apply_illumination_gradient,
    apply_impulse_noise,
)


class TestM06RobustnessGovernance(unittest.TestCase):
    def test_all_32_model_ids_preserved_and_exact_roster_counts(self) -> None:
        self.assertEqual(len(M06_ROSTER_STATUS), 32)
        full_sweep = [k for k, v in M06_ROSTER_STATUS.items() if v["m06_scope"] == "FULL_SWEEP"]
        targeted = [k for k, v in M06_ROSTER_STATUS.items() if v["m06_scope"] == "TARGETED_SWEEP"]
        self.assertEqual(len(full_sweep), 15)
        self.assertEqual(targeted, ["FM04"])

    def test_semantic_config_hash_ignores_key_order_and_metadata(self) -> None:
        cfg_a = {"n_estimators": 300, "max_depth": 35, "random_state": 42, "run_id": "R1"}
        cfg_b = {"random_state": 42, "max_depth": 35, "n_estimators": 300, "run_id": "R2", "timestamp": "2026-11-30"}
        self.assertEqual(semantic_config_sha256(cfg_a), semantic_config_sha256(cfg_b))
        cfg_c = {"n_estimators": 200, "max_depth": 35, "random_state": 42}
        self.assertNotEqual(semantic_config_sha256(cfg_a), semantic_config_sha256(cfg_c))

    def test_m03_perturbation_register_has_16_conditions_and_deterministic_outputs(self) -> None:
        reg_path = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PERTURBATION_REGISTER.yaml"
        reg = yaml.safe_load(reg_path.read_text(encoding="utf-8"))
        conds = list(reg["m00_legacy_perturbations"]) + list(reg["expanded_perturbations"])
        self.assertEqual(len(conds), 16)

        rng = np.random.default_rng(123)
        X = rng.uniform(10.0, 240.0, size=(8, 501)).astype(np.float32)
        X_orig = X.copy()
        for fn, kw in [
            (apply_brightness_shift, {"delta": -20.0}),
            (apply_contrast_scale, {"scale": 0.6}),
            (apply_gaussian_noise, {"sigma": 10.0, "seed": 42}),
            (apply_gaussian_smoothing, {"sigma": 1.0}),
            (apply_gamma, {"gamma": 1.5}),
            (apply_illumination_gradient, {"amplitude": 20.0}),
            (apply_impulse_noise, {"prob": 0.02, "seed": 42}),
            (apply_downsample_interp, {"factor": 4}),
            (apply_combined_corruption, {"shift": -15.0, "scale": 0.85, "sigma": 5.0, "seed": 42}),
        ]:
            out1 = fn(X, **kw)
            out2 = fn(X, **kw)
            self.assertEqual(out1.shape, (8, 501))
            self.assertTrue(np.isfinite(out1).all())
            self.assertGreaterEqual(float(out1.min()), 0.0)
            self.assertLessEqual(float(out1.max()), 255.0)
            self.assertEqual(array_sha256(out1), array_sha256(out2))
        np.testing.assert_array_equal(X, X_orig)

    def test_robustness_metrics_preserve_negative_degradation_and_retention(self) -> None:
        y_true = np.array([10.0, 20.0, 30.0, 40.0], dtype=np.float64)
        clean_pred = np.array([15.0, 25.0, 35.0, 45.0], dtype=np.float64)  # MAE = 5.0
        improved_pred = np.array([11.0, 21.0, 31.0, 41.0], dtype=np.float64)  # MAE = 1.0
        summary = compute_robustness_summary(y_true, clean_pred, {"P_imp": improved_pred}, tolerance_um=20.0)
        self.assertAlmostEqual(summary["abs_degradation_um"], -4.0)
        self.assertAlmostEqual(summary["rel_degradation"], -0.8)
        tol = compute_engineering_tolerances(y_true, clean_pred, tolerances_um=(5.0, 10.0, 20.0, 50.0))
        self.assertAlmostEqual(tol["within_5um_rate"], 1.0)


if __name__ == "__main__":
    unittest.main()
