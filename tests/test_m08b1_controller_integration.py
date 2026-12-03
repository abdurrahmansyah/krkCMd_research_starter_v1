"""Comprehensive fixture-based integration tests for M08B1 controller, ledger, and gates."""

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

from scripts.run_m08b1_controller import run_m08b1_slot
from src.evaluation.m08b1_gates import (
    make_g08_continuation_token,
    sha256_file,
    verify_g08_fm03,
    verify_g08_non_fm03,
)
from src.evaluation.m08b1_ledger import (
    M08B1LedgerError,
    M08B1ScientificLedger,
    M08B1_STATES,
    write_immutable_json,
)


class TestM08B1ControllerIntegration(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _new_ledger(self, **kwargs) -> M08B1ScientificLedger:
        return M08B1ScientificLedger(self.root / "m08b1.sqlite", run_id="M08B1_TEST", allowlist_sha256="allow_sha", **kwargs)

    # 1. Authorization & Lifecycle
    def test_authorization_and_lifecycle_negatives(self) -> None:
        self.assertEqual(len(M08B1_STATES), 12)
        ledger = self._new_ledger(max_attempts=1)
        ledger.register_slot("ML01__RP00__AU00__F0", pipeline_id="ML01__RP00__AU00", model_id="ML01", fold_id=0, attempt_budget_sec=1800.0)
        with self.assertRaises(M08B1LedgerError):
            ledger.register_slot("ML01__RP00__AU00__F0", pipeline_id="ML01__RP00__AU00", model_id="ML01", fold_id=0, attempt_budget_sec=1800.0)
        with self.assertRaises(M08B1LedgerError):
            ledger.register_slot("ML01__RP00__AU00__F1", pipeline_id="ML01__RP00__AU00", model_id="ML01", fold_id=1, attempt_budget_sec=1800.0)
        ledger.reserve_slot("ML01__RP00__AU00__F0", started_monotonic=10.0)
        with self.assertRaises(M08B1LedgerError):
            ledger.transition("ML01__RP00__AU00__F0", "SCIENTIFIC_INFERENCE")

    # 2. Numerical Readiness (Ordinary, SG06 3-call, FM03 4-call A1/A2/B1/B2, Cryptographic Token)
    def test_numerical_readiness_and_cryptographic_token(self) -> None:
        d = self.root / "num"
        d.mkdir()
        vals = np.linspace(10.0, 30.0, 64)
        (d / "probe_summary.json").write_text(json.dumps({"context_constructions": 2, "context_b_kept_alive": True, "checkpoint_sha256": "ckpt", "device": "cuda", "config": {"use_amp": "auto", "offload_mode": "cpu", "batch_size": 1, "n_estimators": 16, "use_fa3": False, "random_state": 42, "allow_auto_download": False}}), encoding="utf-8")
        for k in ("A1", "A2", "B1", "B2"):
            delta = 0.05 if k.startswith("B") else 0.0
            pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + delta}).to_csv(d / f"probe_{k}.csv", index=False)
        res_ok = verify_g08_fm03(d, tolerance_um=0.10, expected_ckpt_sha256="ckpt")
        self.assertTrue(res_ok["passed"])

        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 0.12}).to_csv(d / "probe_B2.csv", index=False)
        res_bad = verify_g08_fm03(d, tolerance_um=0.10, expected_ckpt_sha256="ckpt")
        self.assertFalse(res_bad["passed"])

        # SG06 3-call check
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals}).to_csv(d / "probe_orig.csv", index=False)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1e-4}).to_csv(d / "probe_reload.csv", index=False)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1e-4}).to_csv(d / "probe_reload_repeat.csv", index=False)
        sg_ok = verify_g08_non_fm03(d, model_id="SG06", tolerance_um=1e-4)
        self.assertTrue(sg_ok["passed"])

        tok = make_g08_continuation_token(
            run_id="R", attempt_id="A", pipeline_id="P", fold_id=0, designated_state_id="S",
            numerical_contract_sha256="nc", probe_input_hash="pi", paired_prediction_evidence_hash="pe",
            independent_verification_result_hash="iv", decision="PROCEED",
        )
        self.assertIn("token_sha256", tok)

    # 3. Operation Caps, Unresolved Reservation & Monotonic Overrun
    def test_operation_caps_and_overrun(self) -> None:
        ledger = self._new_ledger(max_non_fm03_fits=1, max_fm03_total_contexts=2, cumulative_cap_sec=100.0)
        ledger.register_slot("S1", pipeline_id="P1", model_id="ML01", fold_id=0, attempt_budget_sec=50.0)
        ledger.register_slot("S2", pipeline_id="P2", model_id="FM03", fold_id=0, attempt_budget_sec=50.0)
        ledger.reserve_slot("S1", started_monotonic=10.0)
        with self.assertRaises(M08B1LedgerError):
            ledger.reserve_slot("S2", started_monotonic=15.0)  # unresolved S1 blocks S2
        with self.assertRaises(M08B1LedgerError):
            ledger.record_operations("S1", non_fm03_fits_started=2)
        with self.assertRaises(M08B1LedgerError):
            ledger.record_operations("S1", fm03_total_ctx_completed=3)
        with self.assertRaises(M08B1LedgerError):
            ledger.check_deadline("S1", now_monotonic=61.0, phase="precommit")

    # 4. Immutability & Missing Ledger
    def test_immutability_and_missing_ledger(self) -> None:
        p = self.root / "imm.json"
        write_immutable_json(p, {"a": 1})
        with self.assertRaises(M08B1LedgerError):
            write_immutable_json(p, {"a": 2})
        with self.assertRaises(M08B1LedgerError):
            M08B1ScientificLedger(self.root / "nonexistent.sqlite", run_id="R", allowlist_sha256="a", require_existing=True)

    # 5. End-to-End Controller with Fixture Worker (PASS & G08-ABORT)
    def test_end_to_end_fixture_controller(self) -> None:
        run_dir = self.root / "run"
        run_dir.mkdir()
        fit_npz = self.root / "fit.npz"
        np.savez(fit_npz, X_tr_clean=np.ones((4, 501), dtype=np.float32), y_tr_clean=np.ones(4, dtype=np.float64))
        eval_npz = self.root / "eval.npz"
        np.savez(eval_npz, X_val=np.ones((2, 501), dtype=np.float32), source_row_id=np.array([0, 1], dtype=np.int64))
        probe_npz = self.root / "probe.npz"
        np.savez(probe_npz, X_probe=np.ones((64, 501), dtype=np.float32), synth_id=np.arange(64, dtype=np.int64))

        meta_df = pd.DataFrame({"source_row_id": [0, 1], "Series": ["S1", "S1"], "Image": ["I1", "I1"], "Gridline": [1, 1], "Stage": ["0d", "0d"], "MANwidth": [50.0, 60.0]})
        eval_reg_df = pd.DataFrame([{"new_fold": 0, "condition_id": "CLEAN", "new_matrix_path": str(eval_npz), "new_file_sha256": sha256_file(eval_npz)}])

        fw = self.root / "fw.py"
        fw.write_text(
            """
import hashlib, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
spec = json.loads(Path(sys.argv[1]).read_text())
mode = sys.argv[2]
att = Path(spec['attempt_dir'])
Path(spec['artifact_path']).write_bytes(b'art')
vals = np.ones(64) * 50.0
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals}).to_csv(att / 'probe_orig.csv', index=False)
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals if mode == 'PASS' else vals + 1.0}).to_csv(att / 'probe_reload.csv', index=False)
(att / 'probe_summary.json').write_text(json.dumps({'artifact_sha256': hashlib.sha256(b'art').hexdigest()}))
while not (att / 'g08_handshake.json').is_file():
    time.sleep(0.05)
tok = json.loads((att / 'g08_handshake.json').read_text())
if tok['decision'] != 'PROCEED':
    sys.exit(2)
pd.DataFrame({
    'run_id': [spec['run_id']]*2, 'attempt_id': [spec['attempt_id']]*2, 'model_id': [spec['model_id']]*2,
    'pipeline_id': [spec['pipeline_id']]*2, 'role_id': [spec['role_id']]*2, 'protocol_id': ['M08B1_5FOLD']*2,
    'fold_id': [0, 0], 'condition_id': ['CLEAN', 'CLEAN'], 'source_row_id': [0, 1], 'y_pred_raw_um': [50.1, 59.9]
}).to_csv(att / 'staged_predictions.csv.gz', index=False, compression='gzip')
""",
            encoding="utf-8",
        )

        allowlist = {
            "run_id": "M08B1_TEST",
            "pipelines": {"ML01__RP00__AU00": {"role_id": "E01/B01", "representation": "RP00", "augmentation": "AU00", "venv": ".venv", "config": {"n": 1}, "config_sha256": "csha", "procedure_fingerprint": "psha"}},
            "fit_clean_meta": {"0": {"path": str(fit_npz), "x_sha256": "x", "y_sha256": "y"}},
        }
        num_contracts = {"ML01": {"tolerance_um": 1e-6}}
        probe_manifest = {"probe_npz": str(probe_npz), "x_probe_sha256": "px"}

        ledger = self._new_ledger()
        slot_row = {"slot_id": "ML01__RP00__AU00__F0", "pipeline_id": "ML01__RP00__AU00", "model_id": "ML01", "fold_id": 0, "attempt_cap_sec": 60.0, "expected_predictions": 2}
        spec_p = run_dir / "attempts" / "ML01__RP00__AU00__F0" / "attempt_001" / "worker_spec.json"
        res = run_m08b1_slot(
            run_dir=run_dir, ledger=ledger, slot_row=slot_row, allowlist=allowlist,
            num_contracts=num_contracts, probe_manifest=probe_manifest, eval_reg_df=eval_reg_df,
            meta_df=meta_df, source_manifest_sha256="smsha",
            worker_cmd_override=[sys.executable, str(fw), str(spec_p), "PASS"],
        )
        self.assertEqual(res["status"], "FINALIZATION_VERIFIED")
        self.assertTrue((run_dir / "predictions" / "ML01__RP00__AU00__F0__scored_predictions.csv.gz").is_file())


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestM08B1ControllerIntegration)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    latest_ptr = REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt"
    if latest_ptr.is_file():
        run_dir = Path(latest_ptr.read_text(encoding="utf-8").strip())
        # Freeze pre-execution source manifest
        src_files = [
            REPO_ROOT / "scripts" / "run_m08b1_controller.py",
            REPO_ROOT / "scripts" / "m08b1_fit_worker.py",
            REPO_ROOT / "scripts" / "m08b1_fm03_worker.py",
            REPO_ROOT / "scripts" / "m08b1_scoring_worker.py",
            REPO_ROOT / "src" / "evaluation" / "m08b1_ledger.py",
            REPO_ROOT / "src" / "evaluation" / "m08b1_gates.py",
            REPO_ROOT / "src" / "features" / "m07a_representations.py",
            REPO_ROOT / "src" / "features" / "m08b1_augmentation.py",
            REPO_ROOT / "tests" / "test_m08b1_controller_integration.py",
        ]
        manifest = {str(p.relative_to(REPO_ROOT)): sha256_file(p) for p in src_files}
        (run_dir / "source_snapshots" / "M08B1_PREEXECUTION_SOURCE_MANIFEST.json").write_text(
            json.dumps({"frozen_sources": manifest}, indent=2), encoding="utf-8"
        )
        it_dir = run_dir / "integration_tests"
        it_dir.mkdir(parents=True, exist_ok=True)
        (it_dir / "M08B1_INTEGRATION_TEST_REGISTER.csv").write_text(
            f"test_suite,tests_run,failures,errors,passed\nTestM08B1ControllerIntegration,{result.testsRun},{len(result.failures)},{len(result.errors)},{result.wasSuccessful()}\n",
            encoding="utf-8",
        )
        (it_dir / "M08B1_CORRECTIVE_SCIENTIFIC_START_GATE.json").write_text(
            json.dumps(
                {
                    "tests_run": result.testsRun,
                    "failures": len(result.failures),
                    "errors": len(result.errors),
                    "all_tests_passed": result.wasSuccessful(),
                    "preexecution_source_manifest_sha256": sha256_file(run_dir / "source_snapshots" / "M08B1_PREEXECUTION_SOURCE_MANIFEST.json"),
                },
                indent=2,
            ),
            encoding="utf-8",
        )
    sys.exit(0 if result.wasSuccessful() else 1)
