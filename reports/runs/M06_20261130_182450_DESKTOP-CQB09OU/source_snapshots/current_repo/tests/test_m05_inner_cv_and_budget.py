import json
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from evaluation.metrics import compute_measurement_agreement, compute_predictive_accuracy  # noqa: E402
from evaluation.m05_inner_cv_worker import FEATURE_COLS, TARGET_COL, load_inner_fold_arrays  # noqa: E402


class TestM05InnerCVAndMetrics(unittest.TestCase):
    def test_ccc_constant_prediction_is_zero_while_pearson_undefined(self):
        y_true = np.array([0.0, 10.0, 50.0, 100.0])
        y_const = np.full(4, 40.0)
        agr = compute_measurement_agreement(y_true, y_const)
        self.assertIsNotNone(agr["lins_ccc"])
        self.assertAlmostEqual(agr["lins_ccc"], 0.0)
        self.assertIsNone(agr["pearson_r"])
        self.assertIsNone(agr["spearman_rho"])

    def test_pooled_oof_mae_unequal_folds(self):
        # Fold 0: 100 rows err=10; Fold 1: 300 rows err=2 -> pooled MAE = (1000+600)/400 = 4.0 (not mean(10,2)=6.0)
        yt = np.zeros(400)
        yp = np.array([10.0] * 100 + [2.0] * 300)
        acc = compute_predictive_accuracy(yt, yp)
        self.assertAlmostEqual(acc["mae_um"], 4.0)

    def test_inner_cv_manifest_completeness_and_isolation(self):
        m05_dirs = sorted((ROOT / "reports" / "runs").glob("M05_*_DESKTOP-CQB09OU"))
        self.assertTrue(len(m05_dirs) >= 1)
        run_dir = m05_dirs[-1]
        man_path = run_dir / "splits" / "M05_INNER_CV_MANIFEST.csv"
        es_path = run_dir / "splits" / "M05_EARLY_STOPPING_MANIFESTS" / "fold_0_early_stopping.csv"

        man = pd.read_csv(man_path)
        self.assertEqual(len(man), 12216)
        self.assertEqual(man["source_row_id"].nunique(), 12216)
        self.assertTrue((man["historical_split"] == "train").all())

        # Pairwise image_group disjointness across the 3 inner folds
        f0 = set(man.loc[man["inner_fold"] == 0, "image_group"])
        f1 = set(man.loc[man["inner_fold"] == 1, "image_group"])
        f2 = set(man.loc[man["inner_fold"] == 2, "image_group"])
        self.assertEqual(len(f0 & f1), 0)
        self.assertEqual(len(f0 & f2), 0)
        self.assertEqual(len(f1 & f2), 0)

        fdata = load_inner_fold_arrays(man_path, es_path, fold_id=0)
        self.assertEqual(fdata["X_tr_full"].shape[1], 501)
        self.assertEqual(fdata["audit"]["val_rows_exposed"], 0)
        self.assertEqual(fdata["audit"]["test_rows_exposed"], 0)
        self.assertEqual(len(FEATURE_COLS), 501)
        self.assertEqual(TARGET_COL, "MANwidth")


if __name__ == "__main__":
    unittest.main()
