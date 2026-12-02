"""Integration-level tests for M08A-F corrective infrastructure (synthetic fixtures only, 0 SG06/FM03 calls)."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08af_acceptance import (
    CorrectiveGateError,
    build_effective_procedure_record,
    verify_g08_before_inference,
    verify_ordered_fitting_membership,
)
from src.evaluation.m08af_budget import (
    CorrectiveLedgerError,
    M08AFCorrectiveScientificLedger,
    write_immutable_json,
)


class TestM08AFCorrectiveInfrastructure(unittest.TestCase):
    def test_ordered_membership_derives_contamination_without_hardcoding(self):
        fit_ids = np.array([10, 11, 12], dtype=np.int64)
        eval_clean = np.array([20, 21], dtype=np.int64)
        eval_overlap = np.array([12, 21], dtype=np.int64)
        ok = verify_ordered_fitting_membership(fit_ids=fit_ids, expected_fit_ids=fit_ids, eval_ids=eval_clean)
        self.assertTrue(ok["ordered_membership_exact"])
        self.assertFalse(ok["heldout_contamination"])
        bad = verify_ordered_fitting_membership(fit_ids=fit_ids, expected_fit_ids=fit_ids, eval_ids=eval_overlap)
        self.assertTrue(bad["heldout_contamination"])

    def test_effective_procedure_never_fabricates_observed_epochs(self):
        rec = build_effective_procedure_record(model_id="DL03", requested_epochs=140, configured_epochs=140, fitted_state_present=True)
        self.assertEqual(rec["observed_epochs"], "NOT_RECORDED")
        self.assertEqual(rec["measured_optimizer_updates"], "NOT_RECORDED")

    def test_g08_before_inference_blocks_excess_diff_and_tampered_abs_diff(self):
        ids = np.arange(4, dtype=np.int64)
        df_bad = pd.DataFrame({
            "probe_row_id": ids,
            "y_probe_orig": [1.0, 2.0, 3.0, 4.0],
            "y_probe_reload": [1.0, 2.0, 3.0, 4.5],
            "abs_diff": [0.0, 0.0, 0.0, 0.0],
        })
        with self.assertRaises(CorrectiveGateError):
            verify_g08_before_inference(reload_probe_csv_df=df_bad, expected_probe_ids=ids, tolerance_um=1e-5)

    def test_immutable_precommit_postcommit_idempotent_publish_and_overrun(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            att = tmp / "att"
            att.mkdir(parents=True)
            pre = att / "gate_precommit.json"
            art = att / "m.pkl"
            pred = att / "p.csv.gz"
            art.write_bytes(b"art")
            pred.write_bytes(b"pred")
            write_immutable_json(pre, {"precommit_passed": True})
            with self.assertRaises(CorrectiveLedgerError):
                write_immutable_json(pre, {"overwritten": True})

            ledger = M08AFCorrectiveScientificLedger(tmp / "c.sqlite", run_id="R26", allowlist_sha256="A1")
            ledger.reserve("P1", 0, budget_sec=100.0, now_monotonic=10.0)
            self.assertAlmostEqual(ledger.remaining_sec("P1", 0, now_monotonic=35.0), 75.0)
            ledger.commit_acceptance("P1", 0, attempt_dir=att, precommit_gate_path=pre, artifact_path=art, prediction_path=pred, precommit_elapsed_sec=80.0)

            # Tampering file bytes after commit detected if verified
            idx = tmp / "accepted_index.json"
            p1 = ledger.publish_idempotent("P1", 0, attempt_dir=att, complete_elapsed_sec=105.0, index_path=idx)
            self.assertFalse(p1["idempotent_replay"])
            p2 = ledger.publish_idempotent("P1", 0, attempt_dir=att, complete_elapsed_sec=105.0, index_path=idx)
            self.assertTrue(p2["idempotent_replay"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
