"""Mandatory Run 31 (M08R-A) readiness implementation tests (Section 61, fixture-only)."""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.reference.aed_original_port_v1 import AEDOriginalPortV1, AEDParams
from src.reference.dlm_original_compat_v1 import DLMOriginalCompatV1
from src.reference.rf05_adapter_v1 import RF05DLMRetrainAdapterV1
from src.reference.m08ra_synthetic_ledger import (
    finalize_job,
    init_synthetic_ledger,
    reserve_job,
    validate_synthetic_input_not_actual,
)


class TestM08RAReferenceReadiness(unittest.TestCase):
    def test_01_invalid_reference_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            with self.assertRaises(ValueError):
                reserve_job(db, "RR01", "RF99", 100.0, {}, {})

    def test_02_unauthorized_actual_data_input(self) -> None:
        with self.assertRaises(PermissionError):
            validate_synthetic_input_not_actual("data/raw/krkCMd_table.csv", 19098)

    def test_03_invalid_synthetic_job_identity(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            with self.assertRaises(ValueError):
                reserve_job(db, "RR99", "RF03", 100.0, {}, {})

    def test_04_wrong_input_shape(self) -> None:
        port = AEDOriginalPortV1()
        with self.assertRaises(ValueError):
            port.predict(np.zeros((6, 500)))

    def test_05_missing_source(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            with self.assertRaises(FileNotFoundError):
                reserve_job(db, "RR01", "RF03", 100.0, {}, {"aed.py": "abc"})

    def test_06_source_hash_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            with self.assertRaises(ValueError):
                reserve_job(db, "RR01", "RF03", 100.0, {"aed.py": "xyz"}, {"aed.py": "abc"})

    def test_07_incorrect_artifact_identity(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.mat"
            p.write_bytes(b"NOT_A_MAT_FILE")
            c = DLMOriginalCompatV1(p, expected_sha256="0" * 64)
            with self.assertRaises(ValueError):
                c.inspect_artifact_and_runtime()

    def test_08_invalid_output_units(self) -> None:
        with self.assertRaises(ValueError):
            AEDOriginalPortV1(AEDParams(output_unit="px"))

    def test_09_missing_required_preprocessing_metadata(self) -> None:
        ad = RF05DLMRetrainAdapterV1()
        with self.assertRaises(ValueError):
            ad.predict(np.zeros((2, 501), dtype=np.float32))

    def test_10_nonfinite_output(self) -> None:
        port = AEDOriginalPortV1()
        x = np.zeros((6, 501), dtype=np.float64)
        x[0, 10] = np.nan
        with self.assertRaises(FloatingPointError):
            port.predict(x)

    def test_11_budget_exhaustion(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            reserve_job(db, "RR01", "RF03", 600.0, {}, {})
            finalize_job(db, "RR01", "FINALIZED", 600.0, 1, "OK")
            reserve_job(db, "RR02", "RF03", 600.0, {}, {})
            finalize_job(db, "RR02", "FINALIZED", 600.0, 1, "OK")
            reserve_job(db, "RR03", "RF04", 600.0, {}, {})
            finalize_job(db, "RR03", "BLOCKED", 600.0, 1, "BLOCKED")
            with self.assertRaises(RuntimeError):
                reserve_job(db, "RR04", "RF04", 10.0, {}, {})

    def test_12_duplicate_job_and_13_unauthorized_retry(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            reserve_job(db, "RR01", "RF03", 100.0, {}, {})
            finalize_job(db, "RR01", "FAILED", 1.5, 1, "FAILED", "err")
            with self.assertRaises(RuntimeError):
                reserve_job(db, "RR01", "RF03", 100.0, {}, {})

    def test_14_missing_initialized_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "missing.sqlite"
            with self.assertRaises(FileNotFoundError):
                reserve_job(db, "RR01", "RF03", 100.0, {}, {})

    def test_15_failed_operation_accounting_and_16_systemic_stop(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "b.sqlite"
            init_synthetic_ledger(db, "R", "D-029", {}, "h")
            reserve_job(db, "RR03", "RF04", 300.0, {}, {})
            finalize_job(db, "RR03", "BLOCKED", 0.25, 1, "BLOCKED_MATLAB_RUNTIME", "No MATLAB")
            from contextlib import closing
            import sqlite3
            with closing(sqlite3.connect(db)) as c:
                row = c.execute("SELECT state, elapsed_sec, ops_count, disposition FROM jobs WHERE job_id='RR03'").fetchone()
            self.assertEqual(row, ("BLOCKED", 0.25, 1, "BLOCKED_MATLAB_RUNTIME"))


if __name__ == "__main__":
    unittest.main()
