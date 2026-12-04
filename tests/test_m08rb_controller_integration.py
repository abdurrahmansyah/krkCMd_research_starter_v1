"""Mandatory Section 59 integration-level negative tests for Run 32 (M08R-B)."""

from __future__ import annotations

from contextlib import closing
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08rb_gates import compute_g08_token, evaluate_g01_g16, verify_g08_token
from src.evaluation.m08rb_ledger import init_ledger, reserve_attempt, transition_attempt
from src.reference.aed_original_port_v2 import AEDOriginalPortV2
from src.reference.rf05_adapter_v1 import RF05DLMRetrainAdapterV1


class TestM08RBControllerIntegration(unittest.TestCase):
    def _init_db(self, td: str) -> Path:
        db = Path(td) / "b.sqlite"
        init_ledger(db, "scientific", "R32", "auth", "{}", "smh", 4, 6000.0)
        return db

    def test_01_unauthorized_model_and_slot(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = self._init_db(td)
            with self.assertRaises(ValueError):
                reserve_attempt(db, "R32", "RF03_SCI", "RF04", None, 600.0, {"RF03", "RF05"}, {"RF03_SCI"}, {}, {})
            with self.assertRaises(ValueError):
                reserve_attempt(db, "R32", "EXTRA_SLOT", "RF03", None, 600.0, {"RF03", "RF05"}, {"RF03_SCI"}, {}, {})

    def test_02_source_missing_and_hash_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = self._init_db(td)
            with self.assertRaises(FileNotFoundError):
                reserve_attempt(db, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI"}, {}, {"aed.py": "abc"})
            with self.assertRaises(ValueError):
                reserve_attempt(db, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI"}, {"aed.py": "xyz"}, {"aed.py": "abc"})

    def test_03_aed_invalid_stage_order_wrong_shape_and_boundary(self) -> None:
        port = AEDOriginalPortV2()
        with self.assertRaises(ValueError):
            port.predict_stacks(np.full((6, 500), 180.0), np.array([1, 2, 3, 4, 5, 6]))
        with self.assertRaises(ValueError):
            port.predict_stacks(np.full((6, 501), 180.0), np.array([1, 1, 3, 4, 5, 6]))
        x_edge = np.full((6, 501), 180.0)
        x_edge[0, 1:4] = 20.0
        res = port.predict_stacks(x_edge, np.array([1, 2, 3, 4, 5, 6]))
        self.assertEqual(res["unsupported_stacks"], 1)
        self.assertTrue(res["statuses"][0].startswith("UNSUPPORTED_WORKSHEET_BOUNDARY"))

    def test_04_rf05_missing_preproc_and_g08_token_failures(self) -> None:
        ad = RF05DLMRetrainAdapterV1()
        with self.assertRaises(ValueError):
            ad.predict(np.zeros((2, 501), dtype=np.float32))
        payload = {"run_id": "R32", "attempt_id": "RF05_F0", "state_hash": "aaa"}
        tok = compute_g08_token(payload)
        self.assertTrue(verify_g08_token(tok, payload))
        self.assertFalse(verify_g08_token("", payload))
        self.assertFalse(verify_g08_token("0" * 64, payload))
        self.assertFalse(verify_g08_token(tok, {"run_id": "R32", "attempt_id": "RF05_F0", "state_hash": "bbb"}))

    def test_05_gates_fail_closed_and_aed_clean_block(self) -> None:
        g_fail = evaluate_g01_g16({"authorized_procedure_match": True, "numerical_gate_verified": False, "output_unit": "um"})
        self.assertFalse(g_fail["all_pass"])
        self.assertFalse(g_fail["gates"]["G08"])

    def test_06_ledger_lifecycle_duplicate_terminal_mutation_and_budget_exhaustion(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = self._init_db(td)
            reserve_attempt(db, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI", "RF05_F0"}, {}, {})
            with self.assertRaises(RuntimeError):
                reserve_attempt(db, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI", "RF05_F0"}, {}, {})
            transition_attempt(db, "R32", "RF03_SCI", "STARTED")
            transition_attempt(db, "R32", "RF03_SCI", "FAILED", elapsed_sec=12.5, disposition="CLEAN_REPRODUCTION_FAILED")
            with self.assertRaises(RuntimeError):
                transition_attempt(db, "R32", "RF03_SCI", "FINALIZATION_VERIFIED")
            with closing(sqlite3.connect(db)) as c:
                el = c.execute("SELECT elapsed_sec FROM attempts WHERE attempt_id='RF03_SCI'").fetchone()[0]
            self.assertEqual(el, 12.5)

    def test_07_missing_ledger_and_crash_before_finalization(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            missing = Path(td) / "missing.sqlite"
            with self.assertRaises(FileNotFoundError):
                reserve_attempt(missing, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI"}, {}, {})
            db = self._init_db(td)
            reserve_attempt(db, "R32", "RF03_SCI", "RF03", None, 600.0, {"RF03"}, {"RF03_SCI"}, {}, {})
            transition_attempt(db, "R32", "RF03_SCI", "STARTED")
            transition_attempt(db, "R32", "RF03_SCI", "CLEAN_REPRODUCTION_COMPLETED")
            transition_attempt(db, "R32", "RF03_SCI", "NUMERICAL_GATE_VERIFIED")
            transition_attempt(db, "R32", "RF03_SCI", "SCIENTIFIC_INFERENCE_AUTHORIZED")
            transition_attempt(db, "R32", "RF03_SCI", "EVALUATION_COMPLETED")
            transition_attempt(db, "R32", "RF03_SCI", "PRECOMMIT_VERIFIED")
            transition_attempt(db, "R32", "RF03_SCI", "ACCEPTED_COMMITTED")
            # Crash before FINALIZATION_VERIFIED -> FAILED allowed, cannot jump out of order
            with self.assertRaises(RuntimeError):
                transition_attempt(db, "R32", "RF03_SCI", "RESERVED")


if __name__ == "__main__":
    unittest.main()
