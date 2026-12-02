"""Comprehensive integration-level negative and positive tests for M08A-C (D-023D, D-023E, D-023F)."""

from __future__ import annotations

import copy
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

from scripts.run_m08ac_inference_worker import validate_inference_spec
from scripts.run_m08ac_training_worker import validate_training_spec
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08a_acceptance import REQUIRED_17_CONDITIONS
from src.evaluation.m08ac_acceptance import (
    evaluate_g01_to_g15_precommit,
    map_runner_resource_fields,
    sha256_file,
)
from src.evaluation.m08ac_authorization import (
    AuthorizationError,
    build_immutable_allowlist,
    canonical_sha256,
    reconcile_execution_manifest,
)
from src.evaluation.m08ac_budget import BudgetLedgerError, M08ACBudgetLedger


def _build_allowlist_and_manifest():
    m05c = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
    rep = REPO_ROOT / "src" / "features" / "m07a_representations.py"
    aug = REPO_ROOT / "src" / "features" / "m07b_augmentation.py"
    al = build_immutable_allowlist(m05c_freeze_path=m05c, rep_source_path=rep, aug_source_path=aug)
    tasks = []
    for s in al["slots"]:
        p = al["pipelines"][s["pipeline_id"]]
        tasks.append({
            "pipeline_id": s["pipeline_id"], "fold_id": s["fold_id"], "approved_role": p["approved_role"],
            "model_id": p["model_id"], "representation": p["representation"], "augmentation": p["augmentation"],
            "env_name": p["env_name"], "backend": p["backend"], "epochs": p["epochs"],
            "config_sha256": p["config_sha256"], "pipeline_fingerprint": p["pipeline_fingerprint"],
        })
    man = {"run_id": "TEST_RUN", "allowlist_sha256": al["allowlist_sha256"], "tasks": tasks}
    return al, man


class TestM08ACGovernanceAndIntegration(unittest.TestCase):
    def test_authorization_12_negative_cases(self):
        al, man = _build_allowlist_and_manifest()
        res = reconcile_execution_manifest(al, man)
        self.assertTrue(res["reconciled"])

        # 1. Extra unauthorized pipeline
        m1 = copy.deepcopy(man)
        m1["tasks"].append(copy.deepcopy(m1["tasks"][0]))
        with self.assertRaises(AuthorizationError):
            reconcile_execution_manifest(al, m1)

        # 2. Missing approved pipeline
        m2 = copy.deepcopy(man)
        m2["tasks"] = [t for t in m2["tasks"] if t["pipeline_id"] != "E03"]
        m2["tasks"] = m2["tasks"][:-3]
        with self.assertRaises(AuthorizationError):
            reconcile_execution_manifest(al, m2)

        # 3-6. Substituted rep/aug/epochs/config/role/fold/duplicate/hash
        for mod_fn in [
            lambda t: t.__setitem__("representation", "RP00"),
            lambda t: t.__setitem__("augmentation", "AU00"),
            lambda t: t.__setitem__("epochs", 70),
            lambda t: t.__setitem__("config_sha256", "0" * 64),
            lambda t: t.__setitem__("fold_id", 9),
            lambda t: t.__setitem__("approved_role", "E99"),
            lambda t: t.__setitem__("pipeline_id", "ML01__RP02__AU00"),
        ]:
            mx = copy.deepcopy(man)
            mod_fn(mx["tasks"][0])
            with self.assertRaises(AuthorizationError):
                reconcile_execution_manifest(al, mx)

        # Duplicate slot
        m_dup = copy.deepcopy(man)
        m_dup["tasks"][1] = copy.deepcopy(m_dup["tasks"][0])
        with self.assertRaises(AuthorizationError):
            reconcile_execution_manifest(al, m_dup)

        # Changed allowlist hash
        m_al = copy.deepcopy(man)
        m_al["allowlist_sha256"] = "bad"
        with self.assertRaises(AuthorizationError):
            reconcile_execution_manifest(al, m_al)

    def test_budget_lifecycle_exclusivity_and_transaction(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            db = tmp / "m08ac_budget.sqlite"
            with self.assertRaises(BudgetLedgerError):
                M08ACBudgetLedger(tmp / "missing.sqlite", require_existing=True)

            corrupt = tmp / "corrupt.sqlite"
            corrupt.write_text("bad", encoding="utf-8")
            with self.assertRaises(BudgetLedgerError):
                M08ACBudgetLedger(corrupt)

            ledger = M08ACBudgetLedger(db, run_id="R1", allowlist_sha256="A1", manifest_sha256="M1")
            with self.assertRaises(BudgetLedgerError):
                M08ACBudgetLedger(db, run_id="WRONG", allowlist_sha256="A1", manifest_sha256="M1", require_existing=True)

            att1 = tmp / "att1"
            ledger.reserve_slot("R1", "ML01__RP05__AU03", 0, attempt_dir=att1, expected_rows=100, now_monotonic=100.0)
            # Unresolved attempt blocks second reservation
            with self.assertRaises(BudgetLedgerError):
                ledger.reserve_slot("R1", "ML01__RP05__AU01", 0, attempt_dir=tmp / "att2", expected_rows=100)
            # Invalid transition
            with self.assertRaises(BudgetLedgerError):
                ledger.transition_state("ML01__RP05__AU03", 0, "ACCEPTED")
            ledger.transition_state("ML01__RP05__AU03", 0, "TRAINING")
            ledger.transition_state("ML01__RP05__AU03", 0, "TRAINED")
            ledger.transition_state("ML01__RP05__AU03", 0, "EVALUATING")
            ledger.transition_state("ML01__RP05__AU03", 0, "SCORED")
            ledger.transition_state("ML01__RP05__AU03", 0, "PREACCEPTANCE_VERIFIED")
            slot = ledger.commit_acceptance_transaction(
                "ML01__RP05__AU03", 0,
                elapsed_sec=12.5, prediction_rows=100,
                artifact_sha256="art", scored_predictions_sha256="pred", gate_report_sha256="gate",
            )
            self.assertEqual(slot["state"], "ACCEPTED")
            # Terminal immutability
            with self.assertRaises(BudgetLedgerError):
                ledger.transition_state("ML01__RP05__AU03", 0, "FAILED")
            # Existing attempt directory blocked
            with self.assertRaises(BudgetLedgerError):
                ledger.reserve_slot("R1", "ML01__RP05__AU01", 0, attempt_dir=att1, expected_rows=100)

    def test_worker_isolation_and_resource_mapping(self):
        with self.assertRaises(ValueError):
            validate_training_spec({"unexpected_field": 1})
        with self.assertRaises(ValueError):
            validate_training_spec({"train_npz_path": "eval_matrices/fold_0__CLEAN.npz"})
        with self.assertRaises(ValueError):
            validate_inference_spec({"y_val_path": "targets.npz"})
        with self.assertRaises(KeyError):
            map_runner_resource_fields({"returncode": 0}, "train")
        mapped = map_runner_resource_fields(
            {"returncode": 0, "timed_out": False, "suspend_detected": False, "violation_reason": None, "elapsed_sec": 1.2, "peak_gpu_used_mb": None},
            "train",
        )
        self.assertIsNone(mapped["peak_vram_delta_mib"])

    def test_precommit_g01_to_g15_positive_and_negative(self):
        al, _ = _build_allowlist_and_manifest()
        pid = "ML01__RP05__AU03"
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            att = tmp / "att"
            db = tmp / "b.sqlite"
            ledger = M08ACBudgetLedger(db, run_id="R1", allowlist_sha256=al["allowlist_sha256"], manifest_sha256="M1")
            ledger.reserve_slot("R1", pid, 0, attempt_dir=att, expected_rows=170)
            for st in ["TRAINING", "TRAINED", "EVALUATING", "SCORED"]:
                ledger.transition_state(pid, 0, st)

            art = att / "m.pkl"
            art.write_bytes(b"fitted")
            art_sha = sha256_file(art)
            tw = att / "tw.json"
            tw.write_text(json.dumps({
                "status": "COMPLETE", "config_sha256": al["pipelines"][pid]["config_sha256"],
                "fit_pop_hash": "fx", "fit_y_hash": "fy", "n_fit_rows": 20,
                "heldout_contamination": False, "actual_epochs": None, "device": "cpu",
                "artifact_sha256": art_sha, "artifact_has_fitted_state": True,
            }))
            tr = att / "tr.json"
            tr.write_text(json.dumps({"returncode": 0, "timed_out": False, "suspend_detected": False, "violation_reason": None, "elapsed_sec": 1.0}))
            ir = att / "ir.json"
            ir.write_text(json.dumps({"returncode": 0, "timed_out": False, "suspend_detected": False, "violation_reason": None, "elapsed_sec": 1.0}))
            sw = att / "sw.json"
            sw.write_text(json.dumps({"status": "COMPLETE"}))

            probe_csv = att / "probe.csv"
            pd.DataFrame({"probe_row_id": np.arange(8), "y_probe_orig": np.ones(8), "y_probe_reload": np.ones(8), "abs_diff": np.zeros(8)}).to_csv(probe_csv, index=False)

            ids = np.arange(10, dtype=np.int64)
            yv = np.linspace(1.0, 10.0, 10, dtype=np.float64)
            ids_sha, y_sha = array_sha256(ids), array_sha256(yv)
            eval_hashes, eval_dtypes, erows, pframes = {}, {}, [], []
            for idx, cid in enumerate(sorted(REQUIRED_17_CONDITIONS)):
                h = array_sha256(np.full((10, 501), float(idx), dtype=np.float32))
                eval_hashes[cid] = h
                eval_dtypes[cid] = "float32"
                erows.append({"fold": 0, "condition_id": cid, "n_rows": 10, "array_sha256": h})
                raw = yv - 2.0
                pframes.append(pd.DataFrame({
                    "pipeline_id": pid, "fold_id": 0, "condition_id": cid, "source_row_id": ids,
                    "y_true_um": yv, "y_pred_raw_um": raw, "y_pred_nonnegative_um": np.maximum(0.0, raw), "units": "um",
                }))
            iw = att / "iw.json"
            iw.write_text(json.dumps({"status": "COMPLETE", "artifact_sha256": art_sha, "probe_sha256": "psha", "eval_matrix_hashes": eval_hashes, "eval_matrix_dtypes": eval_dtypes}))
            sc_csv = att / "scored.csv.gz"
            pd.concat(pframes, ignore_index=True).to_csv(sc_csv, index=False, compression="gzip", float_format="%.17g")

            kw = {
                "allowlist": al, "pipeline_id": pid, "fold_id": 0, "attempt_id": "attempt_001", "attempt_dir": att,
                "ledger_slot": ledger.get_slot(pid, 0), "train_worker_json": tw, "train_runner_json": tr,
                "inf_worker_json": iw, "inf_runner_json": ir, "score_worker_json": sw,
                "artifact_path": art, "reload_probe_csv": probe_csv, "expected_probe_sha256": "psha",
                "expected_probe_n_rows": 8, "reload_tolerance_um": 1e-5, "scored_predictions_csv": sc_csv,
                "eval_matrix_register_df": pd.DataFrame(erows),
                "expected_fit_pop_hash": "fx", "expected_fit_y_hash": "fy", "expected_fit_rows": 20,
                "expected_val_ids_sha256": ids_sha, "expected_y_val_sha256": y_sha, "expected_val_rows": 10,
            }
            pos = evaluate_g01_to_g15_precommit(**kw)
            self.assertTrue(pos["precommit_passed"], msg=str(pos))

            # Tampered abs_diff (worker lied abs_diff=0 while y_probe_reload differs)
            pd.DataFrame({"probe_row_id": np.arange(8), "y_probe_orig": np.ones(8), "y_probe_reload": np.ones(8) + 1.0, "abs_diff": np.zeros(8)}).to_csv(probe_csv, index=False)
            neg = evaluate_g01_to_g15_precommit(**kw)
            self.assertFalse(neg["precommit_passed"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
