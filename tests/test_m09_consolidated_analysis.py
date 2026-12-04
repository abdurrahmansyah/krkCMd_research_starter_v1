"""Section 59 consolidated analysis verification tests for M09."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m09_analysis import compute_pareto_efficient, find_repo_root, lins_ccc, load_and_verify_predictions


class TestM09ConsolidatedAnalysis(unittest.TestCase):
    def test_01_find_repo_root_portable(self) -> None:
        self.assertEqual(find_repo_root(Path(__file__).parent), REPO_ROOT)

    def test_02_duplicate_and_target_and_condition_rejection(self) -> None:
        man = pd.Series({0: 10.0, 1: 20.0})
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "dup.csv"
            pd.DataFrame({"condition_id": ["CLEAN", "CLEAN"], "source_row_id": [0, 0], "y_true_um": [10.0, 10.0], "y_pred_raw_um": [11.0, 11.0]}).to_csv(p, index=False)
            with self.assertRaises(ValueError):
                load_and_verify_predictions([p], man, {"CLEAN"})

            p2 = Path(td) / "bad_t.csv"
            pd.DataFrame({"condition_id": ["CLEAN", "CLEAN"], "source_row_id": [0, 1], "y_true_um": [10.0, 99.0], "y_pred_raw_um": [11.0, 20.0]}).to_csv(p2, index=False)
            with self.assertRaises(ValueError):
                load_and_verify_predictions([p2], man, {"CLEAN"})

            p3 = Path(td) / "bad_c.csv"
            pd.DataFrame({"condition_id": ["CLEAN", "P01"], "source_row_id": [0, 1], "y_true_um": [10.0, 20.0], "y_pred_raw_um": [11.0, 20.0]}).to_csv(p3, index=False)
            with self.assertRaises(ValueError):
                load_and_verify_predictions([p3], man, {"CLEAN"})

    def test_03_pareto_unrounded_dominance(self) -> None:
        df = pd.DataFrame({"x": [10.0, 10.0001, 15.0], "y": [30.0, 30.0, 20.0]})
        eff = compute_pareto_efficient(df, "x", "y")
        self.assertEqual(eff.tolist(), [True, False, True])

    def test_04_lins_ccc_exact(self) -> None:
        a = np.array([1.0, 2.0, 3.0, 4.0])
        self.assertAlmostEqual(lins_ccc(a, a), 1.0, places=12)


if __name__ == "__main__":
    unittest.main()
