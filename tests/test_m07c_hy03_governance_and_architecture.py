"""Focused M07C governance, architecture, input/target, and readiness-gate unit tests."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from src.features.m07c_hy03_inputs import TargetStandardizer, prepare_hy03_inputs
from src.models.hy03_multiscale_cnn import (
    EXPECTED_PARAM_COUNTS,
    HY03_VARIANT_SPECS,
    build_hy03_model,
    model_state_sha256,
)

ROOT = Path(__file__).resolve().parents[1]
M07C_DIR = sorted((ROOT / "reports" / "runs").glob("M07C_*"))[-1]


class TestM07CHY03GovernanceAndArchitecture(unittest.TestCase):
    def test_six_authorized_variants_and_param_counts(self) -> None:
        self.assertEqual(len(HY03_VARIANT_SPECS), 6)
        for vid, exp_n in EXPECTED_PARAM_COUNTS.items():
            m = build_hy03_model(vid)
            act_n = sum(p.numel() for p in m.parameters() if p.requires_grad)
            self.assertEqual(act_n, exp_n)
        with self.assertRaises(ValueError):
            build_hy03_model("HY03-V07")

    def test_v01_v02_and_v04_v05_init_parity(self) -> None:
        torch.manual_seed(42)
        m1 = build_hy03_model("HY03-V01")
        torch.manual_seed(42)
        m2 = build_hy03_model("HY03-V02")
        self.assertEqual(model_state_sha256(m1), model_state_sha256(m2))

        torch.manual_seed(42)
        m4 = build_hy03_model("HY03-V04")
        torch.manual_seed(42)
        m5 = build_hy03_model("HY03-V05")
        self.assertEqual(model_state_sha256(m4), model_state_sha256(m5))

    def test_batch_size_one_and_gate_bounds(self) -> None:
        x = np.full((2, 501), 127.5, dtype=np.float32)
        for vid in HY03_VARIANT_SPECS:
            m = build_hy03_model(vid).eval()
            xin = [torch.from_numpy(a[:1]) for a in prepare_hy03_inputs(x[:1], vid)]
            with torch.no_grad():
                if vid == "HY03-V06":
                    out, g = m.forward_with_gate(*xin)
                    self.assertEqual(g.shape, (1, 64))
                    self.assertTrue(bool((g >= 0).all() and (g <= 1).all()))
                else:
                    out = m(*xin)
            self.assertEqual(out.shape, (1, 1))

    def test_target_standardizer_ddof0_and_floor(self) -> None:
        y = np.array([10.0, 20.0, 30.0], dtype=np.float64)
        std = TargetStandardizer().fit(y)
        self.assertAlmostEqual(std.mu_train, 20.0, places=12)
        self.assertAlmostEqual(std.std_train, float(np.std(y, ddof=0)), places=12)
        y_inv = std.inverse_transform(std.transform(y).reshape(-1))
        np.testing.assert_allclose(y_inv, y, atol=1e-5)

        y_const = np.array([5.0, 5.0, 5.0], dtype=np.float64)
        std_c = TargetStandardizer().fit(y_const)
        self.assertEqual(std_c.scale_train, 1e-8)

    def test_blocked_determinism_gate_enforced(self) -> None:
        rd = pd.read_csv(M07C_DIR / "synthetic_tests" / "M07C_SYNTHETIC_READINESS_MATRIX.csv")
        self.assertEqual(len(rd), 6)
        self.assertTrue(bool((rd["status"] == "BLOCKED_DETERMINISM").all()))
        # Confirm zero actual-data scientific predictions were created
        self.assertEqual(len(list((M07C_DIR / "predictions").glob("*.csv*"))), 0)


if __name__ == "__main__":
    unittest.main()
