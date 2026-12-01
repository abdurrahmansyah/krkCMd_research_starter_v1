"""Unit tests for M07B controlled training-only augmentation and governance."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.features.m07a_representations import apply_representation
from src.features.m07b_augmentation import (
    AUTHORIZED_MATRIX,
    INHERITED_AU00_PIPELINES,
    generate_augmented_profiles,
)

ROOT = Path(__file__).resolve().parents[1]
M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"


class TestM07BAugmentationAndGovernance(unittest.TestCase):
    def test_augmentation_determinism_and_bounds(self) -> None:
        rng = np.random.default_rng(123)
        x = rng.uniform(20.0, 220.0, size=(32, 501)).astype(np.float32)
        for policy in ["AU01", "AU02", "AU03", "AU04"]:
            aug1, df1 = generate_augmented_profiles(x, fold_id=0, policy_code=policy)
            aug2, df2 = generate_augmented_profiles(x, fold_id=0, policy_code=policy)
            self.assertEqual(aug1.shape, (32, 501))
            self.assertEqual(len(df1), 32)
            np.testing.assert_array_equal(aug1, aug2)
            pd.testing.assert_frame_equal(df1, df2)
            self.assertTrue(np.all(np.isfinite(aug1)))
            self.assertGreaterEqual(float(np.min(aug1)), 0.0)
            self.assertLessEqual(float(np.max(aug1)), 255.0)

    def test_representation_after_augmentation(self) -> None:
        rng = np.random.default_rng(7)
        x = rng.uniform(10.0, 240.0, size=(16, 501)).astype(np.float32)
        aug, _ = generate_augmented_profiles(x, fold_id=1, policy_code="AU04")
        x_combined = np.concatenate([x, aug], axis=0)
        for rp, exp_dim in [("RP00", 501), ("RP02", 501), ("RP05", 1002)]:
            feat = apply_representation(x_combined, rp)
            self.assertEqual(feat.shape, (32, exp_dim))
            self.assertTrue(np.all(np.isfinite(feat)))

    def test_authorized_matrix_and_m07b_artifacts(self) -> None:
        self.assertEqual(len(AUTHORIZED_MATRIX), 17)
        self.assertEqual(len(INHERITED_AU00_PIPELINES), 8)
        recomp = json.loads((M07B_DIR / "verification" / "M07B_METRIC_RECOMPUTATION.json").read_text())
        self.assertEqual(recomp["status"], "PASS")
        self.assertEqual(recomp["new_oof_rows_verified"], 3530424)
        agg = pd.read_csv(M07B_DIR / "metrics" / "M07B_OOF_AGGREGATE_RAW.csv")
        self.assertEqual(len(agg), 17)
        self.assertEqual(int((agg["source_phase"] == "NEW_M07B").sum()), 17)
        fb = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_BALANCED_DESIGN.csv")
        self.assertEqual(len(fb), 25)
        self.assertEqual(int((fb["source_phase"] == "NEW_M07B").sum()), 17)
        self.assertEqual(int((fb["source_phase"] == "INHERITED_M07A_AU00").sum()), 8)
        fc = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_M07A_M07B_COMBINED.csv")
        self.assertEqual(len(fc), 41)


if __name__ == "__main__":
    unittest.main()
