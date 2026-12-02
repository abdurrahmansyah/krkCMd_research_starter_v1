"""Safe analysis-only unit tests for M08A-R metric policy separation, Pareto dominance & clipping."""

from __future__ import annotations

import sys
from pathlib import Path
import unittest

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08ar_corrected_metrics_and_pareto import _ccc, _policy_metrics, compute_exact_pareto


class TestM08ARAnalysisOnly(unittest.TestCase):
    def test_raw_vs_nonneg_separation_and_tolerances(self):
        yt = np.array([0.0, 10.0, 20.0, 50.0], dtype=np.float64)
        yr = np.array([-5.0, 12.0, 18.0, 55.0], dtype=np.float64)
        yn = np.maximum(0.0, yr)
        rm = _policy_metrics(yt, yr)
        nm = _policy_metrics(yt, yn)
        self.assertGreater(rm["mae_um"], nm["mae_um"])
        self.assertIn("tol_5um", rm)
        self.assertIn("tol_50um", rm)
        self.assertNotIn("tol_30um", rm)
        self.assertTrue(np.isfinite(_ccc(yt, yr)))

    def test_exact_pareto_dominance_and_ties(self):
        df = pd.DataFrame({
            "pipeline_id": ["A", "B", "C_tie", "D_dom"],
            "raw_clean_mae_um": [14.8, 18.9, 18.9, 20.0],
            "raw_mean_corrupted_mae_um": [39.0, 24.4, 24.4, 25.0],
        })
        res = compute_exact_pareto(df)
        eff = dict(zip(res["pipeline_id"], res["is_pareto_efficient"]))
        self.assertTrue(eff["A"])
        self.assertTrue(eff["B"])
        self.assertTrue(eff["C_tie"])
        self.assertFalse(eff["D_dom"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
