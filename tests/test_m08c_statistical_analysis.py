"""Section 46 & 47 mathematical correctness fixtures and negative tests for M08C."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08c_budget import init_stat_ledger, record_scheme
from src.evaluation.m08c_cluster_statistics import (
    ENDPOINT_IDS,
    MODEL_IDX,
    evaluate_endpoints_from_multiplicity,
    evaluate_endpoints_independent_loop,
)
from src.evaluation.m08c_intervals import classify_interval_direction, compute_intervals


class TestM08CStatisticalAnalysis(unittest.TestCase):
    def _make_fixture(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[np.ndarray]]:
        # 4 clusters across 4 Series (unequal sizes: 10, 20, 15, 25; zero-width: 2, 0, 3, 5)
        S = np.zeros((7, 17, 4), dtype=np.float64)
        N = np.array([10.0, 20.0, 15.0, 25.0])
        S_zero = np.zeros((7, 17, 4), dtype=np.float64)
        N_zero = np.array([2.0, 0.0, 3.0, 5.0])
        for m in range(7):
            for c in range(17):
                S[m, c, :] = (m + 1) * (c + 1) * N
                S_zero[m, c, :] = (m + 2) * (c + 1) * N_zero
        masks = [np.array([True, False, False, False]), np.array([False, True, False, False]), np.array([False, False, True, False]), np.array([False, False, False, True])]
        return S, N, S_zero, N_zero, masks

    def test_01_identical_predictions_zero_and_known_clean_diff(self) -> None:
        S, N, Sz, Nz, _ = self._make_fixture()
        S[MODEL_IDX["E06"], :, :] = S[MODEL_IDX["E01"], :, :]
        W = np.ones((1, 4), dtype=np.float64)
        res = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz)
        self.assertAlmostEqual(float(res["effects"]["C1a"][0][0]), 0.0, places=12)
        self.assertAlmostEqual(float(res["effects"]["C1b"][0][0]), 0.0, places=12)

    def test_02_unequal_cluster_weighting_and_multiplicity(self) -> None:
        S, N, Sz, Nz, _ = self._make_fixture()
        # Make E06 - E01 CLEAN error = 1.0 on cluster 0 (size 10) and 5.0 on cluster 1 (size 20)
        S[MODEL_IDX["E01"], 0, :] = 0.0
        S[MODEL_IDX["E06"], 0, :] = np.array([10.0, 100.0, 0.0, 0.0])
        W = np.array([[2.0, 1.0, 0.0, 0.0]])  # weighted mean = (2*10 + 1*100) / (2*10 + 1*20) = 120 / 40 = 3.0
        res = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz)
        self.assertAlmostEqual(float(res["effects"]["C1a"][0][0]), 3.0, places=12)

    def test_03_mean_corrupted_excludes_clean_and_c4_model_specific_max(self) -> None:
        S, N, Sz, Nz, _ = self._make_fixture()
        # Set CLEAN huge for E05, should not affect C3; set E10 worst at cond 1, E07 worst at cond 2
        S[MODEL_IDX["E05"], 0, :] = 1e6 * N
        S[MODEL_IDX["E01"], 1:, :] = 10.0 * N
        S[MODEL_IDX["E05"], 1:, :] = 12.0 * N
        S[MODEL_IDX["E10"], 1:, :] = 5.0 * N
        S[MODEL_IDX["E10"], 1, :] = 20.0 * N
        S[MODEL_IDX["E07"], 1:, :] = 6.0 * N
        S[MODEL_IDX["E07"], 2, :] = 25.0 * N
        W = np.ones((1, 4), dtype=np.float64)
        res = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz)
        self.assertAlmostEqual(float(res["effects"]["C3"][0][0]), 2.0, places=12)
        self.assertAlmostEqual(float(res["effects"]["C4"][0][0]), 20.0 - 25.0, places=12)
        self.assertEqual(int(res["c4_e10_worst_cond_idx"][0]), 1)
        self.assertEqual(int(res["c4_e07_worst_cond_idx"][0]), 2)

    def test_04_c5_zero_denominator_and_missing_series_sb_invalid(self) -> None:
        S, N, Sz, Nz, masks = self._make_fixture()
        # Select only cluster 1 where N_zero[1] == 0
        W = np.array([[0.0, 4.0, 0.0, 0.0]])
        res = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz)
        self.assertFalse(bool(res["valid"]["C5"][0]))
        self.assertTrue(bool(res["valid"]["C1a"][0]))
        res_sb = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz, series_cluster_masks=masks, series_balanced=True)
        self.assertFalse(bool(res_sb["valid"]["C1a"][0]))
        self.assertFalse(bool(res_sb["valid"]["C5"][0]))

    def test_05_vectorized_matches_independent_loop(self) -> None:
        S, N, Sz, Nz, masks = self._make_fixture()
        W = np.array([[1, 1, 1, 1], [2, 0, 1, 1], [1, 1, 2, 0]], dtype=np.float64)
        v_res = evaluate_endpoints_from_multiplicity(W, S, N, Sz, Nz)
        i_res = evaluate_endpoints_independent_loop(W, S, N, Sz, Nz)
        for eid in ENDPOINT_IDS:
            np.testing.assert_allclose(v_res["effects"][eid][0], i_res[eid], rtol=0.0, atol=1e-9, equal_nan=True)

    def test_06_intervals_quantiles_and_bonferroni(self) -> None:
        vals = np.linspace(-10.0, 10.0, 10000)
        valid = np.ones(10000, dtype=bool)
        iv = compute_intervals(vals, valid, include_bonferroni=True)
        self.assertEqual(iv["marg_dir"], "INCLUDES_ZERO")
        self.assertLess(iv["bonf_lo"], iv["marg_lo"])
        self.assertGreater(iv["bonf_hi"], iv["marg_hi"])
        self.assertEqual(classify_interval_direction(-2.0, 0.0), "INCLUDES_ZERO")
        self.assertEqual(classify_interval_direction(-2.0, -0.1), "ENTIRELY_BELOW_ZERO")

    def test_07_budget_ledger_guards(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_stat_ledger(db, "R33", "a", "c", "s", max_draws=20000, max_cum_sec=1800.0)
            record_scheme(db, "R33", "STRATIFIED", "FINALIZED", 10000, 1.0, "h1")
            with self.assertRaises(RuntimeError):
                record_scheme(db, "R33", "STRATIFIED", "FINALIZED", 10000, 1.0, "h1")
            with self.assertRaises(RuntimeError):
                record_scheme(db, "R33", "EXTRA", "FINALIZED", 10001, 1.0, "h2")


if __name__ == "__main__":
    unittest.main()
