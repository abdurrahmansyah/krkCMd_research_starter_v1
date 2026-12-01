"""Audit-only unit tests for M07B-R (zero model fit, zero predict, zero forward pass)."""

from __future__ import annotations

import json
import math
import unittest
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
M07BR_DIR = sorted((ROOT / "reports" / "runs").glob("M07BR_*"))[-1]


class TestM07BRAuditOnly(unittest.TestCase):
    def test_stop_gate_zero_execution_allowances(self) -> None:
        man = yaml.safe_load((M07BR_DIR / "preflight" / "M07BR_EXECUTION_MANIFEST.yaml").read_text(encoding="utf-8"))
        self.assertEqual(man["scientific_fitting_allowance"], 0)
        self.assertEqual(man["scientific_inference_allowance"], 0)
        self.assertEqual(man["new_scientific_prediction_allowance"], 0)
        self.assertEqual(man["hy03_executable_implementation_allowance"], 0)

    def test_augmentation_and_eval_matrix_identities(self) -> None:
        aug = json.loads((M07BR_DIR / "augmentation_audit" / "M07BR_AUGMENTATION_ARRAY_HASH_VERIFICATION.json").read_text(encoding="utf-8"))
        self.assertTrue(aug["all_hashes_match"])
        self.assertEqual(len(aug["matrices"]), 12)
        ev = json.loads((M07BR_DIR / "evaluation_identity_audit" / "M07BR_EVALUATION_MATRIX_REUSE_AUDIT.json").read_text(encoding="utf-8"))
        self.assertEqual(ev["total_matrices"], 51)
        self.assertTrue(ev["all_hashes_match"])
        self.assertTrue(ev["all_row_orders_exact_match_clean"])

    def test_independent_metric_recomputation_and_rp_hash(self) -> None:
        rp = json.loads((M07BR_DIR / "source_snapshots" / "M07BR_REPRESENTATION_HASH_RECONCILIATION.json").read_text(encoding="utf-8"))
        self.assertEqual(rp["classification"], "CURRENT_SOURCE_MATCHES_HISTORICAL_HASH")
        rec = json.loads((M07BR_DIR / "numerical_verification" / "M07BR_INDEPENDENT_METRIC_VERIFICATION.json").read_text(encoding="utf-8"))
        self.assertEqual(rec["status"], "PASS")
        self.assertLess(rec["max_mae_diff_um"], 1e-10)

    def test_analytical_hy03_shapes_and_params(self) -> None:
        self.assertEqual(math.floor((501 + 2 * 1 - 3) / 1 + 1), 501)
        self.assertEqual(math.floor((501 - 2) / 2 + 1), 250)
        p_df = pd.read_csv(M07BR_DIR / "m07c_design" / "M07C_HY03_PARAMETER_COUNT_REGISTER.csv")
        p_map = dict(zip(p_df["component"], p_df["analytical_trainable_params"]))
        self.assertEqual(int(p_map["single_stream_branch_total"]), 61056)
        self.assertEqual(int(p_map["single_stream_total (V01-V03)"]), 63169)
        self.assertEqual(int(p_map["dual_concat_total (V04-V05)"]), 126273)
        self.assertEqual(int(p_map["dual_gated_total (V06)"]), 132481)

    def test_no_executable_hy03_files_created(self) -> None:
        self.assertFalse(any(ROOT.glob("src/**/hy03*.py")))
        self.assertFalse(any(ROOT.glob("scripts/*hy03*train*.py")))


if __name__ == "__main__":
    unittest.main()
