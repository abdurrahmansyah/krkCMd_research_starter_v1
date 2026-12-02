"""Integration and governance negative/positive tests for M08A (D-021G)."""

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

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08a_acceptance import REQUIRED_17_CONDITIONS, evaluate_16_point_evidence, sha256_file
from src.evaluation.m08a_budget import BudgetLedgerError, M08ABudgetLedger
from src.features.m08a_augmentation import generate_m08a_augmented_profiles


def _make_valid_evidence(tmp_path: Path):
    run_dir = tmp_path / "run"
    run_dir.mkdir(parents=True, exist_ok=True)
    db_path = run_dir / "m08a_budget.sqlite"
    ledger = M08ABudgetLedger(db_path)
    ledger.reserve_slot("RUN", "ML01__RP00__AU00", 0, attempt_id="attempt_001", attempt_budget_sec=1800.0)
    ledger.transition_state("ML01__RP00__AU00", 0, "TRAINING")
    ledger.transition_state("ML01__RP00__AU00", 0, "TRAINED")
    ledger.transition_state("ML01__RP00__AU00", 0, "EVALUATING")

    art = run_dir / "model.pkl"
    art.write_bytes(b"fitted-state-bytes")
    art_sha = sha256_file(art)

    tw = run_dir / "train_worker.json"
    tw.write_text(json.dumps({
        "status": "COMPLETE",
        "config_sha256": "cfg123",
        "fit_pop_hash": "fit123",
        "n_fit_rows": 100,
        "heldout_contamination": False,
        "actual_epochs": None,
        "device": "cpu",
        "artifact_sha256": art_sha,
        "artifact_has_fitted_state": True,
    }), encoding="utf-8")

    tr = run_dir / "train_runner.json"
    tr.write_text(json.dumps({
        "returncode": 0, "timed_out": False, "suspend_detected": False, "violation_reason": None
    }), encoding="utf-8")

    eval_hashes = {}
    eval_dtypes = {}
    eval_rows = []
    pred_frames = []
    ids = np.arange(10, dtype=np.int64)
    y_val = np.linspace(0.0, 10.0, 10, dtype=np.float64)
    ids_sha = array_sha256(ids)
    y_sha = array_sha256(y_val)

    for idx, cid in enumerate(sorted(REQUIRED_17_CONDITIONS)):
        arr = np.full((10, 501), float(idx), dtype=np.float32)
        h = array_sha256(arr)
        eval_hashes[cid] = h
        eval_dtypes[cid] = "float32"
        eval_rows.append({
            "fold": 0, "condition_id": cid, "n_rows": 10,
            "array_sha256": h, "y_val_sha256": y_sha, "source_row_id_sha256": ids_sha,
        })
        raw = y_val - 0.5
        pred_frames.append(pd.DataFrame({
            "pipeline_id": "ML01__RP00__AU00",
            "fold": 0,
            "condition_id": cid,
            "source_row_id": ids,
            "y_true": y_val,
            "y_pred_raw": raw,
            "y_pred_nonneg": np.maximum(0.0, raw),
            "units": "um",
        }))

    iw = run_dir / "inf_worker.json"
    iw.write_text(json.dumps({
        "status": "COMPLETE",
        "artifact_sha256": art_sha,
        "reload_artifact_hash_match": True,
        "inference_used_reloaded_artifact": True,
        "reload_max_diff_um": 0.0,
        "eval_matrix_hashes": eval_hashes,
        "eval_matrix_dtypes": eval_dtypes,
    }), encoding="utf-8")

    ir = run_dir / "inf_runner.json"
    ir.write_text(json.dumps({
        "returncode": 0, "timed_out": False, "suspend_detected": False, "violation_reason": None
    }), encoding="utf-8")

    probe = run_dir / "probe.csv"
    pd.DataFrame({"abs_diff": [0.0, 1e-7]}).to_csv(probe, index=False)

    pq = run_dir / "preds.csv.gz"
    pd.concat(pred_frames, ignore_index=True).to_csv(pq, index=False, compression="gzip", float_format="%.17g")

    return {
        "ledger": ledger,
        "db_path": db_path,
        "kwargs": {
            "pipeline_spec": {"eligible": True, "config_sha256": "cfg123", "epochs": None, "expected_device": "cpu"},
            "fold_id": 0,
            "attempt_id": "attempt_001",
            "ledger_slot": ledger.get_slot("ML01__RP00__AU00", 0),
            "train_worker_json": tw,
            "train_runner_json": tr,
            "inf_worker_json": iw,
            "inf_runner_json": ir,
            "artifact_path": art,
            "reload_probe_csv": probe,
            "predictions_parquet": pq,
            "eval_matrix_register_df": pd.DataFrame(eval_rows),
            "expected_fit_pop_hash": "fit123",
            "expected_fit_rows": 100,
            "expected_val_ids_sha256": ids_sha,
            "expected_y_val_sha256": y_sha,
            "expected_val_rows": 10,
            "atomic_commit_ok": True,
        },
    }


class TestM08AGovernanceAndIntegration(unittest.TestCase):
    def test_positive_16_point_evidence_acceptance(self):
        with tempfile.TemporaryDirectory() as td:
            fx = _make_valid_evidence(Path(td))
            res = evaluate_16_point_evidence(**fx["kwargs"])
            self.assertTrue(res["accepted"])
            self.assertEqual(res["passed_count"], 16)

    def test_ledger_no_silent_recreation_and_corruption_fail_closed(self):
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            missing_db = tmp_path / "missing.sqlite"
            with self.assertRaises(BudgetLedgerError):
                M08ABudgetLedger(missing_db, require_existing=True)

            corrupt_db = tmp_path / "corrupt.sqlite"
            corrupt_db.write_text("not a sqlite database", encoding="utf-8")
            with self.assertRaises(BudgetLedgerError):
                M08ABudgetLedger(corrupt_db)

    def test_ledger_lifecycle_immutability_and_no_retry(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "budget.sqlite"
            ledger = M08ABudgetLedger(db)
            ledger.reserve_slot("R1", "P1", 0)
            with self.assertRaises(BudgetLedgerError):
                ledger.reserve_slot("R1", "P1", 0)
            with self.assertRaises(BudgetLedgerError):
                ledger.reserve_slot("R1", "P2", 0, attempt_id="attempt_002")
            with self.assertRaises(BudgetLedgerError):
                ledger.transition_state("P1", 0, "TRAINED")
            ledger.transition_state("P1", 0, "FAILED", failure_reason="boom")
            with self.assertRaises(BudgetLedgerError):
                ledger.transition_state("P1", 0, "TRAINING")

    def test_ledger_monotonic_deadline_and_restart_persistence(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "budget.sqlite"
            ledger = M08ABudgetLedger(db)
            t0 = ledger.reserve_slot("R1", "P1", 0, attempt_budget_sec=100.0, now_monotonic=1000.0)
            self.assertAlmostEqual(ledger.remaining_deadline_sec("P1", 0, now_monotonic=t0 + 40.0), 60.0)
            self.assertEqual(ledger.remaining_deadline_sec("P1", 0, now_monotonic=t0 + 120.0), 0.0)

            reopened = M08ABudgetLedger(db, require_existing=True)
            slot = reopened.get_slot("P1", 0)
            self.assertIsNotNone(slot)
            self.assertEqual(slot["state"], "RESERVED")

    def test_negative_16_point_evidence_gates(self):
        defects = [
            "ineligible", "bad_attempt_id", "missing_train_worker", "nonzero_returncode",
            "timed_out", "artifact_hash_mismatch", "cpu_fallback", "reload_diff_too_large",
            "duplicate_keys", "wrong_row_ids", "eval_hash_mismatch", "missing_condition",
            "nonfinite_raw", "wrong_y_true", "bad_nonneg_clip", "atomic_commit_false",
        ]
        for defect in defects:
            with tempfile.TemporaryDirectory() as td:
                tmp_path = Path(td)
                fx = _make_valid_evidence(tmp_path)
                kw = fx["kwargs"]
                if defect == "ineligible":
                    kw["pipeline_spec"]["eligible"] = False
                elif defect == "bad_attempt_id":
                    kw["attempt_id"] = "attempt_002"
                elif defect == "missing_train_worker":
                    kw["train_worker_json"] = tmp_path / "does_not_exist.json"
                elif defect == "nonzero_returncode":
                    d = json.loads(kw["inf_runner_json"].read_text())
                    d["returncode"] = 1
                    kw["inf_runner_json"].write_text(json.dumps(d))
                elif defect == "timed_out":
                    d = json.loads(kw["train_runner_json"].read_text())
                    d["timed_out"] = True
                    kw["train_runner_json"].write_text(json.dumps(d))
                elif defect == "artifact_hash_mismatch":
                    kw["artifact_path"].write_bytes(b"tampered-bytes")
                elif defect == "cpu_fallback":
                    kw["pipeline_spec"]["expected_device"] = "cuda:0"
                elif defect == "reload_diff_too_large":
                    pd.DataFrame({"abs_diff": [1.0]}).to_csv(kw["reload_probe_csv"], index=False)
                elif defect == "duplicate_keys":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df.iloc[1, df.columns.get_loc("source_row_id")] = df.iloc[0, df.columns.get_loc("source_row_id")]
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "wrong_row_ids":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df["source_row_id"] = df["source_row_id"] + 999
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "eval_hash_mismatch":
                    d = json.loads(kw["inf_worker_json"].read_text())
                    d["eval_matrix_hashes"]["CLEAN"] = "0" * 64
                    kw["inf_worker_json"].write_text(json.dumps(d))
                elif defect == "missing_condition":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df = df.loc[df["condition_id"] != "P16_combined"]
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "nonfinite_raw":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df.iloc[0, df.columns.get_loc("y_pred_raw")] = np.nan
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "wrong_y_true":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df["y_true"] = df["y_true"] + 1.0
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "bad_nonneg_clip":
                    df = pd.read_csv(kw["predictions_parquet"])
                    df["y_pred_nonneg"] = df["y_pred_raw"]
                    df.to_csv(kw["predictions_parquet"], index=False, compression="gzip", float_format="%.17g")
                elif defect == "atomic_commit_false":
                    kw["atomic_commit_ok"] = False

                res = evaluate_16_point_evidence(**kw)
                self.assertFalse(res["accepted"], msg=f"Expected failure for defect={defect}")
                self.assertLess(res["passed_count"], 16, msg=f"Expected <16 gates for defect={defect}")

    def test_m08a_augmentation_namespace_determinism(self):
        X = np.full((16, 501), 120.0, dtype=np.float32)
        a1, _ = generate_m08a_augmented_profiles(X, fold_id=0, policy_code="AU04")
        a2, _ = generate_m08a_augmented_profiles(X, fold_id=0, policy_code="AU04")
        b1, _ = generate_m08a_augmented_profiles(X, fold_id=1, policy_code="AU04")
        self.assertTrue(np.array_equal(a1, a2))
        self.assertFalse(np.array_equal(a1, b1))
        self.assertGreaterEqual(float(a1.min()), 0.0)
        self.assertLessEqual(float(a1.max()), 255.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
