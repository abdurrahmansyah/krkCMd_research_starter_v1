"""Reusable negative & positive tests for M07D 16-point acceptance gate, SQLite budget, and provenance (Section 43)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import numpy as np

from src.evaluation.m07d_acceptance import REQUIRED_17_CONDITIONS, evaluate_16_point_acceptance
from src.evaluation.m07d_budget import BudgetLedgerError, M07DBudgetLedger
from src.evaluation.m07d_provenance import verify_matrix_identity


def valid_ctx() -> dict:
    return {
        "authorized_variant_fold": True,
        "attempt_id": "attempt_001",
        "budget_reserved": True,
        "retry_attempted": False,
        "train_worker_status": "COMPLETE",
        "inf_worker_status": "COMPLETE",
        "runner_present": True,
        "runner_returncode": 0,
        "runner_status": "PASS",
        "watchdog_present": True,
        "timed_out": False,
        "suspend_detected": False,
        "violation_reason": None,
        "artifact_exists": True,
        "artifact_hash_match": True,
        "artifact_has_fitted_state": True,
        "config_verified": True,
        "fit_pop_hash_match": True,
        "fit_membership_exact": True,
        "heldout_contamination": False,
        "epochs_match": True,
        "updates_match": True,
        "cpu_fallback_used": False,
        "reload_probe_present": True,
        "reload_artifact_hash_match": True,
        "reload_max_diff_um": 1e-7,
        "reload_tolerance_um": 1e-5,
        "inference_used_reloaded_artifact": True,
        "canonical_keys_unique": True,
        "prediction_count_exact": True,
        "heldout_membership_exact": True,
        "heldout_row_order_exact": True,
        "eval_matrix_hashes_match": True,
        "eval_dtypes_match": True,
        "conditions_present": list(REQUIRED_17_CONDITIONS),
        "all_raw_predictions_finite": True,
        "targets_exact_match": True,
        "units_um": True,
        "nonnegative_clipping_exact": True,
        "atomic_commit_ok": True,
    }


class TestM07DGovernanceAndAcceptance(unittest.TestCase):
    def test_valid_positive_16_point_acceptance(self) -> None:
        res = evaluate_16_point_acceptance(valid_ctx())
        self.assertTrue(res["accepted"])
        self.assertEqual(res["passed_count"], 16)

    def test_all_negative_acceptance_cases(self) -> None:
        neg_mutations = [
            ("unauthorized_variant", {"authorized_variant_fold": False}),
            ("unauthorized_fold", {"authorized_variant_fold": False}),
            ("incorrect_training_policy", {"config_verified": False}),
            ("missing_budget_reservation", {"budget_reserved": False}),
            ("unauthorized_retry_attempt", {"attempt_id": "attempt_002"}),
            ("retry_flag_true", {"retry_attempted": True}),
            ("missing_train_worker", {"train_worker_status": None}),
            ("failed_train_worker", {"train_worker_status": "FAILED"}),
            ("missing_inf_worker", {"inf_worker_status": None}),
            ("missing_runner_record", {"runner_present": False}),
            ("nonzero_runner_rc", {"runner_returncode": 1}),
            ("failed_runner_status", {"runner_status": "FAIL"}),
            ("missing_watchdog", {"watchdog_present": False}),
            ("timeout", {"timed_out": True}),
            ("suspend_event", {"suspend_detected": True}),
            ("resource_violation", {"violation_reason": "RAM_EXCEEDED"}),
            ("missing_fitted_artifact", {"artifact_exists": False}),
            ("incorrect_artifact_hash", {"artifact_hash_match": False}),
            ("metadata_only_artifact", {"artifact_has_fitted_state": False}),
            ("failed_reload_parity", {"reload_max_diff_um": 1e-4}),
            ("missing_paired_reload_probe", {"reload_probe_present": False}),
            ("reload_artifact_mismatch", {"reload_artifact_hash_match": False}),
            ("inference_not_reloaded", {"inference_used_reloaded_artifact": False}),
            ("incorrect_training_membership", {"fit_membership_exact": False}),
            ("heldout_row_contamination", {"heldout_contamination": True}),
            ("incorrect_fitting_pop_hash", {"fit_pop_hash_match": False}),
            ("incorrect_eval_array_hash", {"eval_matrix_hashes_match": False}),
            ("incorrect_eval_dtype", {"eval_dtypes_match": False}),
            ("incorrect_eval_row_order", {"heldout_row_order_exact": False}),
            ("missing_condition", {"conditions_present": list(REQUIRED_17_CONDITIONS - {"P16_combined"})}),
            ("duplicate_prediction_keys", {"canonical_keys_unique": False}),
            ("wrong_prediction_count", {"prediction_count_exact": False}),
            ("nonfinite_predictions", {"all_raw_predictions_finite": False}),
            ("incorrect_manwidth", {"targets_exact_match": False}),
            ("incorrect_nonnegative_clipping", {"nonnegative_clipping_exact": False}),
            ("incorrect_epoch_count", {"epochs_match": False}),
            ("incorrect_optimizer_updates", {"updates_match": False}),
            ("unauthorized_cpu_fallback", {"cpu_fallback_used": True}),
            ("atomic_acceptance_interrupted", {"atomic_commit_ok": False}),
        ]
        for label, patch in neg_mutations:
            ctx = valid_ctx()
            ctx.update(patch)
            res = evaluate_16_point_acceptance(ctx)
            self.assertFalse(res["accepted"], msg=f"Expected rejection for {label}")

    def test_sqlite_budget_crash_restart_no_retry_and_corruption(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            db_p = Path(td) / "budget.sqlite"
            ledger = M07DBudgetLedger(db_p, max_attempts=2, max_cumulative_sec=100.0, max_prediction_rows=1000)
            ledger.reserve_slot("RUN1", "ML01__RP05__CD01", 0, "attempt_001")
            ledger.finalize_slot("ML01__RP05__CD01", 0, terminal_state="FAILED", elapsed_sec=50.0, prediction_rows=0, accepted=False, failure_reason="boom")

            # Simulate controller restart: consumed slot & elapsed time persist, retry forbidden
            ledger2 = M07DBudgetLedger(db_p, max_attempts=2, max_cumulative_sec=100.0, max_prediction_rows=1000)
            totals = ledger2.get_totals()
            self.assertEqual(totals["consumed_attempts"], 1)
            self.assertAlmostEqual(totals["used_cumulative_sec"], 50.0)
            with self.assertRaises(BudgetLedgerError):
                ledger2.reserve_slot("RUN1", "ML01__RP05__CD01", 0, "attempt_001")
            with self.assertRaises(BudgetLedgerError):
                ledger2.reserve_slot("RUN1", "ML01__RP05__CD01", 0, "attempt_002")

            # Exceeding max_attempts or cumulative time fails closed
            ledger2.reserve_slot("RUN1", "ML05__RP05__CD01", 0, "attempt_001")
            ledger2.finalize_slot("ML05__RP05__CD01", 0, terminal_state="COMPLETE", elapsed_sec=60.0, prediction_rows=500, accepted=True)
            with self.assertRaises(BudgetLedgerError):
                ledger2.reserve_slot("RUN1", "DL03__RP05__CD01", 0, "attempt_001")

            # Corrupted ledger raises BudgetLedgerError
            corrupt_p = Path(td) / "corrupt.sqlite"
            corrupt_p.write_bytes(b"not a sqlite file")
            with self.assertRaises(BudgetLedgerError):
                M07DBudgetLedger(corrupt_p)

    def test_worker_matrix_identity_rejection(self) -> None:
        x = np.ones((4, 501), dtype=np.float32)
        ids = np.array([10, 20, 30, 40], dtype=np.int64)
        sha = verify_matrix_identity(x, ids, expected_array_sha="wrong", expected_ids=ids) if False else None
        from src.evaluation.m06_data_and_perturbations import array_sha256
        good_sha = array_sha256(x).upper()
        self.assertEqual(verify_matrix_identity(x, ids, expected_array_sha=good_sha, expected_ids=ids), good_sha)
        with self.assertRaises(ValueError):
            verify_matrix_identity(x, ids, expected_array_sha="BADSHA", expected_ids=ids)
        with self.assertRaises(ValueError):
            verify_matrix_identity(x, np.array([40, 30, 20, 10], dtype=np.int64), expected_array_sha=good_sha, expected_ids=ids)
        with self.assertRaises(ValueError):
            verify_matrix_identity(x.astype(np.float64), ids, expected_array_sha=good_sha, expected_ids=ids)


if __name__ == "__main__":
    unittest.main()
