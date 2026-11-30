import json
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from evaluation.m05_inner_cv_worker import load_inner_fold_arrays  # noqa: E402
from evaluation.m05c_search_spaces import decode_optuna_params, encode_baseline_for_optuna  # noqa: E402


class TestM05CGovernanceAndIsolation(unittest.TestCase):
    def test_search_space_encoding_decoding_roundtrip(self):
        # RealMLP hidden_sizes categorical encoding
        enc_dl03 = encode_baseline_for_optuna("DL03", {"n_epochs": 100, "lr": 0.04, "hidden_sizes": [256, 256, 256]})
        self.assertEqual(enc_dl03["hidden_sizes_key"], "uniform_256")
        dec_dl03 = decode_optuna_params("DL03", enc_dl03)
        self.assertEqual(dec_dl03["hidden_sizes"], [256, 256, 256])
        self.assertFalse(dec_dl03["use_early_stopping"])
        self.assertEqual(dec_dl03["val_fraction"], 0.0)

        # ML05 conditional subsample_freq=1 preserved
        enc_ml05 = encode_baseline_for_optuna("ML05", {"n_estimators": 500, "num_leaves": 63, "learning_rate": 0.05, "subsample": 0.8, "colsample_bytree": 0.8, "min_child_samples": 20})
        dec_ml05 = decode_optuna_params("ML05", enc_ml05)
        self.assertEqual(dec_ml05["subsample_freq"], 1)

        # DL02 divisibility constraint enforced
        with self.assertRaises(ValueError):
            decode_optuna_params("DL02", {"n_blocks": 3, "d_block": 65, "lr": 0.0005, "attention_dropout": 0.1, "ffn_dropout": 0.1})

    def test_isolated_train_npz_loader_never_exposes_val_or_test(self):
        m05_dir = ROOT / "reports" / "runs" / "M05_20261127_212657_DESKTOP-CQB09OU"
        m05c_dirs = sorted((ROOT / "reports" / "runs").glob("M05C_*_DESKTOP-CQB09OU"))
        self.assertTrue(len(m05c_dirs) >= 1)
        run_dir = m05c_dirs[-1]

        fdata = load_inner_fold_arrays(
            m05_dir / "splits" / "M05_INNER_CV_MANIFEST.csv",
            m05_dir / "splits" / "M05_EARLY_STOPPING_MANIFESTS" / "fold_0_early_stopping.csv",
            fold_id=0,
            train_npz=run_dir / "authorized_data" / "m05c_train_only.npz",
            train_meta_csv=run_dir / "authorized_data" / "m05c_train_meta.csv",
        )
        self.assertTrue(fdata["audit"].get("isolated_train_npz"))
        self.assertEqual(fdata["audit"]["val_rows_exposed"], 0)
        self.assertEqual(fdata["audit"]["test_rows_exposed"], 0)
        self.assertEqual(fdata["X_tr_full"].shape[0] + fdata["X_eval"].shape[0], 12216)

    def test_d012b_reconciliation_exactly_8_exempt_and_max_84_remaining(self):
        m05c_dirs = sorted((ROOT / "reports" / "runs").glob("M05C_*_DESKTOP-CQB09OU"))
        run_dir = m05c_dirs[-1]
        rec = pd.read_csv(run_dir / "governance" / "M05C_TECHNICAL_FAILURE_RECONCILIATION.csv")
        alloc = pd.read_csv(run_dir / "governance" / "M05C_REMAINING_TRIAL_ALLOCATIONS.csv")
        self.assertEqual(len(rec), 8)
        self.assertTrue((rec["reconciliation_status"] == "PRE_FIT_TECHNICAL_FAILURE_EXEMPT").all())
        self.assertEqual(int(alloc["remaining_trials_m05c"].sum()), 84)


if __name__ == "__main__":
    unittest.main()
