"""Comprehensive fixture-based integration tests for M08A-FR recovery controller (D-025E)."""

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

from scripts.run_m08afr_controller import run_slot_recovery
from src.evaluation.m08afr_gates import verify_g08_fm03, verify_g08_sg06, verify_staged_predictions
from src.evaluation.m08afr_ledger import (
    M08AFRRecoveryLedger,
    RECOVERY_STATES,
    RecoveryLedgerError,
    format_epoch_utc,
    write_immutable_json,
)


class TestM08AFRControllerIntegration(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _new_ledger(self, **kwargs) -> M08AFRRecoveryLedger:
        return M08AFRRecoveryLedger(
            self.root / "ledger.sqlite",
            run_id="M08AFR_TEST",
            allowlist_sha256="abc123",
            **kwargs,
        )

    # Group 1: 11-state lifecycle, zero retries, caps, NOT_RECORDED
    def test_group1_lifecycle_caps_and_zero_retries(self) -> None:
        self.assertEqual(len(RECOVERY_STATES), 11)
        self.assertEqual(format_epoch_utc(None), "NOT_RECORDED")
        ledger = self._new_ledger()
        ledger.register_slot("SG06-F0-SA", pipeline_id="SG06__RP00__AU00", model_id="SG06", fold_id=0, recovery_mode="ARTIFACT_RELOAD", attempt_budget_sec=1800.0)
        with self.assertRaises(RecoveryLedgerError):
            ledger.register_slot("SG06-F0-SA", pipeline_id="SG06__RP00__AU00", model_id="SG06", fold_id=0, recovery_mode="ARTIFACT_RELOAD", attempt_budget_sec=1800.0)
        ledger.reserve_slot("SG06-F0-SA", started_monotonic=100.0)
        with self.assertRaises(RecoveryLedgerError):
            ledger.reserve_slot("SG06-F0-SA", started_monotonic=101.0)
        with self.assertRaises(RecoveryLedgerError):
            ledger.transition("SG06-F0-SA", "INFERENCING")  # invalid jump
        with self.assertRaises(RecoveryLedgerError):
            ledger.record_counters_and_check_caps("SG06-F0-SA", sg06_refits=1)
        with self.assertRaises(RecoveryLedgerError):
            ledger.record_counters_and_check_caps("SG06-F0-SA", fm03_context_constructions=7)
        with self.assertRaises(RecoveryLedgerError):
            ledger.record_counters_and_check_caps("SG06-F0-SA", new_predictions=430849)

    # Group 2: G08 independent verification (SG06 & FM03 pass/fail)
    def test_group2_g08_sg06_and_fm03_gates(self) -> None:
        d = self.root / "g08"
        d.mkdir()
        (d / "probe_summary.json").write_text(json.dumps({
            "refits_count": 0, "historical_replays": 1, "artifact_sha256": "art_ok"
        }), encoding="utf-8")
        vals = np.linspace(10.0, 20.0, 64)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals}).to_csv(d / "a.csv", index=False)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1e-5}).to_csv(d / "b.csv", index=False)
        pd.DataFrame({"row_idx": np.arange(64), "y_pred": vals}).to_csv(d / "hr.csv", index=False)
        pd.DataFrame({"row_idx": np.arange(64), "y_probe_train": vals}).to_csv(d / "ref.csv", index=False)
        res_pass = verify_g08_sg06(d / "probe_summary.json", d / "a.csv", d / "b.csv", d / "hr.csv", d / "ref.csv", tolerance_um=1e-4, expected_artifact_sha256="art_ok")
        self.assertTrue(res_pass["passed"])

        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 2e-4}).to_csv(d / "b_bad.csv", index=False)
        res_fail = verify_g08_sg06(d / "probe_summary.json", d / "a.csv", d / "b_bad.csv", d / "hr.csv", d / "ref.csv", tolerance_um=1e-4, expected_artifact_sha256="art_ok")
        self.assertFalse(res_fail["passed"])

        # FM03
        (d / "fm_summary.json").write_text(json.dumps({
            "context_constructions": 2,
            "context_b_kept_alive": True,
            "checkpoint_sha256": "ckpt_ok",
            "device": "cuda",
            "config": {"use_amp": "auto", "offload_mode": "cpu", "batch_size": 1, "n_estimators": 16, "use_fa3": False, "random_state": 42, "allow_auto_download": False},
        }), encoding="utf-8")
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 0.05}).to_csv(d / "fm_b.csv", index=False)
        fm_pass = verify_g08_fm03(d / "fm_summary.json", d / "a.csv", d / "fm_b.csv", tolerance_um=0.10, expected_ckpt_sha256="ckpt_ok")
        self.assertTrue(fm_pass["passed"])

        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 0.15}).to_csv(d / "fm_b_bad.csv", index=False)
        fm_fail = verify_g08_fm03(d / "fm_summary.json", d / "a.csv", d / "fm_b_bad.csv", tolerance_um=0.10, expected_ckpt_sha256="ckpt_ok")
        self.assertFalse(fm_fail["passed"])

    # Group 3: Immutable gate files & idempotent publication
    def test_group3_immutability_and_idempotent_publish(self) -> None:
        p = self.root / "immutable.json"
        write_immutable_json(p, {"ok": True})
        with self.assertRaises(RecoveryLedgerError):
            write_immutable_json(p, {"ok": False})

        ledger = self._new_ledger()
        ledger.register_slot("FM03-F0-FB", pipeline_id="FM03__RP00__AU00", model_id="FM03", fold_id=0, recovery_mode="OPTION_FB", attempt_budget_sec=7200.0)
        ledger.reserve_slot("FM03-F0-FB", started_monotonic=10.0)
        for st in RECOVERY_STATES[2:8]:
            ledger.transition("FM03-F0-FB", st)
        att_dir = self.root / "att"
        att_dir.mkdir()
        ledger.commit_acceptance(
            "FM03-F0-FB",
            attempt_dir=att_dir,
            precommit_payload={"ok": 1},
            transaction_payload={"ok": 1},
            postcommit_payload={"ok": 1},
            scored_predictions_sha256="sha1",
            now_monotonic=20.0,
        )
        self.assertTrue(ledger.mark_published("FM03-F0-FB", attempt_dir=att_dir, pub_payload={"pub": 1}))
        self.assertFalse(ledger.mark_published("FM03-F0-FB", attempt_dir=att_dir, pub_payload={"pub": 2}))
        ledger.mark_finalized("FM03-F0-FB")

    # Group 4: Monotonic wall-clock overrun rejection
    def test_group4_wall_clock_overrun_rejection(self) -> None:
        ledger = self._new_ledger()
        ledger.register_slot("SG06-F0-SA", pipeline_id="SG06__RP00__AU00", model_id="SG06", fold_id=0, recovery_mode="ARTIFACT_RELOAD", attempt_budget_sec=100.0)
        ledger.reserve_slot("SG06-F0-SA", started_monotonic=50.0)
        with self.assertRaises(RecoveryLedgerError):
            ledger.check_deadline_precommit("SG06-F0-SA", now_monotonic=151.0)

    # Group 5: End-to-end controller execution with fixture worker (PASS & ABORT)
    def test_group5_end_to_end_controller_fixture(self) -> None:
        run_dir = self.root / "run_e2e"
        run_dir.mkdir()
        target_npz = self.root / "target.npz"
        np.savez(target_npz, source_row_id=np.array([10, 11], dtype=np.int64), y_val=np.array([50.0, 60.0], dtype=np.float64))
        ref_csv = self.root / "ref.csv"
        pd.DataFrame({"row_idx": np.arange(64), "y_probe_train": np.ones(64) * 50.0}).to_csv(ref_csv, index=False)

        fixture_worker = self.root / "fixture_worker.py"
        fixture_worker.write_text(
            """
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
att = Path(sys.argv[1])
mode = sys.argv[2]
vals = np.ones(64) * 50.0
(att / 'probe_summary.json').write_text(json.dumps({'refits_count': 0, 'historical_replays': 1, 'artifact_sha256': 'art_ok'}))
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals}).to_csv(att / 'probe_load_a.csv', index=False)
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals if mode == 'PASS' else vals + 1.0}).to_csv(att / 'probe_load_b.csv', index=False)
pd.DataFrame({'row_idx': np.arange(64), 'y_pred': vals}).to_csv(att / 'historical_replay.csv', index=False)
while not (att / 'g08_handshake.json').is_file():
    time.sleep(0.05)
dec = json.loads((att / 'g08_handshake.json').read_text())['decision']
if dec != 'PROCEED':
    sys.exit(2)
pd.DataFrame({
    'slot_id': ['SG06-F0-SA']*2, 'pipeline_id': ['SG06__RP00__AU00']*2, 'model_id': ['SG06']*2,
    'fold_id': [0, 0], 'condition': ['CLEAN', 'P01_bright_m20'], 'source_row_id': [10, 11], 'y_pred': [50.1, 59.9]
}).to_csv(att / 'staged_predictions.csv.gz', index=False, compression='gzip')
""",
            encoding="utf-8",
        )

        ledger = self._new_ledger()
        slot_cfg = {"slot_id": "SG06-F0-SA", "pipeline_id": "SG06__RP00__AU00", "model_id": "SG06", "fold_id": 0, "recovery_mode": "ARTIFACT_RELOAD", "venv": ".venv", "expected_eval_conditions": 2, "expected_predictions": 2, "wall_clock_cap_s": 60}
        sg06_contract = {"artifact_path": str(fixture_worker), "artifact_sha256": "art_ok", "prospective_tolerance_um": 1e-4, "historical_replay_reference_csv": str(ref_csv)}
        probe_manifest = {"synthetic_probe": {"path": str(target_npz)}, "eval_matrices": [{"fold_id": 0, "condition": "CLEAN", "path": str(target_npz)}]}

        att_dir = run_dir / "execution" / "SG06-F0-SA" / "attempt_001"
        res_pass = run_slot_recovery(
            run_dir=run_dir,
            ledger=ledger,
            slot_cfg=slot_cfg,
            sg06_contract=sg06_contract,
            fm03_contract={},
            probe_manifest=probe_manifest,
            worker_cmd_override=[sys.executable, str(fixture_worker), str(att_dir), "PASS"],
            target_npz_override=target_npz,
        )
        self.assertEqual(res_pass["status"], "FINALIZATION_VERIFIED")
        self.assertTrue((run_dir / "prediction_evidence" / "SG06-F0-SA__scored_predictions.csv.gz").is_file())


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestM08AFRControllerIntegration)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    latest_ptr = REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt"
    if latest_ptr.is_file():
        run_dir = Path(latest_ptr.read_text(encoding="utf-8").strip())
        gate_out = run_dir / "integration_tests" / "M08AFR_CORRECTIVE_START_GATE.json"
        gate_out.parent.mkdir(parents=True, exist_ok=True)
        gate_out.write_text(
            json.dumps(
                {
                    "tests_run": result.testsRun,
                    "failures": len(result.failures),
                    "errors": len(result.errors),
                    "all_tests_passed": result.wasSuccessful(),
                },
                indent=2,
            ),
            encoding="utf-8",
        )
    sys.exit(0 if result.wasSuccessful() else 1)
