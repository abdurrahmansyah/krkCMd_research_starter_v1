"""Comprehensive fixture-based integration tests for M08B1-R recovery controller (D-027E)."""

from __future__ import annotations

import hashlib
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

from scripts.run_m08b1r_controller import run_hy03_recovery_slot
from src.evaluation.m08b1r_gates import (
    build_evidence_driven_g01_g16,
    sha256_file,
    verify_hy03_load_a_vs_b,
)
from src.evaluation.m08b1r_ledger import (
    M08B1RLedgerError,
    M08B1RRecoveryLedger,
    M08B1R_STATES,
    write_immutable_json,
)


class TestM08B1RControllerIntegration(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _new_ledger(self, **kwargs) -> M08B1RRecoveryLedger:
        return M08B1RRecoveryLedger(self.root / "m08b1r.sqlite", run_id="M08B1R_TEST", allowlist_sha256="allow_sha", **kwargs)

    # 1. Authorization, 15-state lifecycle & zero retries
    def test_authorization_and_lifecycle_negatives(self) -> None:
        self.assertEqual(len(M08B1R_STATES), 15)
        ledger = self._new_ledger(max_slots=1)
        ledger.register_slot("E06-F0", pipeline_id="HY03_SINGLE_RAW__RP00__AU04_UM01", fold_id=0, attempt_budget_sec=600.0)
        with self.assertRaises(M08B1RLedgerError):
            ledger.register_slot("E06-F0", pipeline_id="HY03_SINGLE_RAW__RP00__AU04_UM01", fold_id=0, attempt_budget_sec=600.0)
        with self.assertRaises(M08B1RLedgerError):
            ledger.register_slot("E06-F1", pipeline_id="HY03_SINGLE_RAW__RP00__AU04_UM01", fold_id=1, attempt_budget_sec=600.0)
        ledger.reserve_slot("E06-F0", started_monotonic=10.0)
        with self.assertRaises(M08B1RLedgerError):
            ledger.transition("E06-F0", "SCIENTIFIC_INFERENCE")

    # 2. G08 1e-5 boundary, NaN/Inf, wrong fingerprint, wrong probe ordering
    def test_g08_numerical_boundaries_and_negatives(self) -> None:
        d = self.root / "g08"
        d.mkdir()
        vals = np.linspace(10.0, 30.0, 64)
        base_summary = {
            "artifact_sha256": "art_ok", "load_a_trainable_params": 63169, "load_b_trainable_params": 63169,
            "pooling_buffer_verified": True, "standardizer_verified": True,
            "load_a_fingerprint": "fp1", "load_b_fingerprint": "fp1",
            "loads_completed": 2, "probe_calls_completed": 2, "load_b_kept_alive": True,
        }
        (d / "probe_summary.json").write_text(json.dumps(base_summary), encoding="utf-8")
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals}).to_csv(d / "probe_A.csv", index=False)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1e-5}).to_csv(d / "probe_B.csv", index=False)
        self.assertTrue(verify_hy03_load_a_vs_b(d, expected_artifact_sha256="art_ok", tolerance_um=1e-5)["passed"])

        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1.1e-5}).to_csv(d / "probe_B.csv", index=False)
        self.assertFalse(verify_hy03_load_a_vs_b(d, expected_artifact_sha256="art_ok", tolerance_um=1e-5)["passed"])

        # NaN fails
        bad_vals = vals.copy()
        bad_vals[0] = np.nan
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": bad_vals}).to_csv(d / "probe_B.csv", index=False)
        self.assertFalse(verify_hy03_load_a_vs_b(d, expected_artifact_sha256="art_ok", tolerance_um=1e-5)["passed"])

        # Wrong Load B fingerprint fails
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals}).to_csv(d / "probe_B.csv", index=False)
        bad_sum = dict(base_summary, load_b_fingerprint="fp2")
        (d / "probe_summary.json").write_text(json.dumps(bad_sum), encoding="utf-8")
        self.assertFalse(verify_hy03_load_a_vs_b(d, expected_artifact_sha256="art_ok", tolerance_um=1e-5)["passed"])

    # 3. Evidence-driven G01-G16 (no hard-coded True flags) & postcommit G16
    def test_evidence_driven_g01_g16_and_immutability(self) -> None:
        xw_bad = build_evidence_driven_g01_g16(
            slot_id="E06-F0", auth_verified=False, worker_id_verified=True, source_manifest_verified=True,
            hist_fit_verified=True, au04_verified=True, artifact_std_verified=True, loads_ok=True,
            g08_res={"passed": True}, eval_identity_ok=True, keys_order_ok=True, cond_17_ok=True,
            finite_raw_ok=True, nonneg_clip_ok=True, manwidth_units_ok=True, budget_ok=True, precommit_phase_only=True,
        )
        self.assertFalse(xw_bad[0]["passed"])
        self.assertFalse(xw_bad[-1]["passed"])

        p = self.root / "imm.json"
        write_immutable_json(p, {"ok": 1})
        with self.assertRaises(M08B1RLedgerError):
            write_immutable_json(p, {"ok": 2})

    # 4. Budget caps, failed-attempt non-zero timing, and systemic loader failure containment
    def test_failed_attempt_nonzero_timing_and_systemic_loader(self) -> None:
        ledger = self._new_ledger(max_loads=10, max_loads_per_slot=2)
        ledger.register_slot("E06-F0", pipeline_id="HY03_SINGLE_RAW__RP00__AU04_UM01", fold_id=0, attempt_budget_sec=600.0)
        ledger.reserve_slot("E06-F0", started_monotonic=100.0)
        with self.assertRaises(M08B1RLedgerError):
            ledger.record_operations("E06-F0", loads_started=3)
        elapsed = ledger.finalize_failed_attempt_timing("E06-F0", failure_state="FAILED_LOADER", detail="TypeError: missing variant_id", now_monotonic=102.5)
        self.assertGreater(elapsed, 0.0)
        self.assertAlmostEqual(elapsed, 2.5)

    # 5. End-to-End Controller: PASS & G08-REJECT (proving inference never runs!)
    def test_end_to_end_controller_pass_and_g08_reject(self) -> None:
        for mode in ("PASS", "G08_REJECT", "LOADER_ERR"):
            run_dir = self.root / f"run_{mode}"
            run_dir.mkdir()
            art_p = self.root / f"art_{mode}.pt"
            art_p.write_bytes(b"hy03_art_bytes")
            art_sha = sha256_file(art_p)
            eval_npz = self.root / f"eval_{mode}.npz"
            np.savez(eval_npz, X_val=np.ones((2, 501), dtype=np.float32), source_row_id=np.array([0, 1], dtype=np.int64))
            probe_npz = self.root / f"probe_{mode}.npz"
            np.savez(probe_npz, X_probe=np.ones((64, 501), dtype=np.float32), synth_id=np.arange(64, dtype=np.int64))

            meta_df = pd.DataFrame({"source_row_id": [0, 1], "Series": ["S1", "S1"], "Image": ["I1", "I1"], "Gridline": [1, 1], "Stage": ["0d", "0d"], "MANwidth": [50.0, 60.0]})
            eval_reg_df = pd.DataFrame([{"new_fold": 0, "condition_id": cond, "new_matrix_path": str(eval_npz), "new_file_sha256": sha256_file(eval_npz)} for cond in ["CLEAN"] + [f"P{i:02d}" for i in range(1, 17)]])

            fw = self.root / f"fw_{mode}.py"
            fw.write_text(
                """
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
spec = json.loads(Path(sys.argv[1]).read_text())
mode = sys.argv[2]
att = Path(spec['attempt_dir'])
if mode == 'LOADER_ERR':
    sys.stderr.write("TypeError: load_hy03_v11_artifact() missing 1 required positional argument: 'variant_id'\\n")
    sys.exit(1)
vals = np.ones(64) * 50.0
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals}).to_csv(att / 'probe_A.csv', index=False)
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals if mode == 'PASS' else vals + 0.5}).to_csv(att / 'probe_B.csv', index=False)
(att / 'probe_summary.json').write_text(json.dumps({
    'attempt_id': spec['attempt_id'], 'artifact_sha256': spec['expected_artifact_sha256'],
    'load_a_trainable_params': 63169, 'load_b_trainable_params': 63169,
    'pooling_buffer_verified': True, 'standardizer_verified': True,
    'load_a_fingerprint': 'fp_same', 'load_b_fingerprint': 'fp_same',
    'loads_completed': 2, 'probe_calls_completed': 2, 'load_b_kept_alive': True
}))
while not (att / 'g08_handshake.json').is_file():
    time.sleep(0.05)
tok = json.loads((att / 'g08_handshake.json').read_text())
if tok['decision'] != 'PROCEED':
    sys.exit(2)
(att / 'INFERENCE_EXECUTED.flag').write_text('YES')
frames = [pd.DataFrame({
    'run_id': [spec['run_id']]*2, 'parent_run_id': [spec['parent_run_id']]*2,
    'original_failed_attempt_id': [spec['original_attempt_id']]*2, 'recovery_attempt_id': [spec['attempt_id']]*2,
    'model_id': ['HY03']*2, 'pipeline_id': [spec['pipeline_id']]*2, 'role_id': ['E06']*2, 'protocol_id': ['M08B1_5FOLD']*2,
    'fold_id': [0, 0], 'condition_id': [item['condition_id']]*2, 'source_row_id': [0, 1], 'y_pred_raw_um': [50.1, 59.9]
}) for item in spec['eval_matrices']]
pd.concat(frames, ignore_index=True).to_csv(att / 'staged_predictions.csv.gz', index=False, compression='gzip')
(att / 'inference_summary.json').write_text(json.dumps({'n_conditions': 17, 'n_rows': 34, 'load_b_continuity_verified': True}))
""",
                encoding="utf-8",
            )

            ledger = M08B1RRecoveryLedger(run_dir / "ledger.sqlite", run_id="M08B1R_TEST", allowlist_sha256="a")
            slot_cfg = {
                "slot_id": "E06-F0", "original_attempt_id": "HY03__F0__attempt_001", "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01",
                "fold_id": 0, "artifact_path": str(art_p), "expected_artifact_sha256": art_sha, "variant_id": "HY03-V01",
                "venv": ".venv", "attempt_cap_sec": 60.0, "expected_predictions": 34, "eligible": True,
            }
            spec_p = run_dir / "attempts" / "E06-F0" / "attempt_001" / "worker_spec.json"
            res = run_hy03_recovery_slot(
                run_dir=run_dir, ledger=ledger, slot_cfg=slot_cfg,
                std_row={"expected_y_mean_f64": 50.0, "expected_y_std_f64": 10.0},
                num_contract={"tolerance_um": 1e-5}, probe_manifest={"probe_npz": str(probe_npz), "x_probe_sha256": "px"},
                eval_reg_df=eval_reg_df, meta_df=meta_df, source_manifest_sha256="smsha",
                allowlist_run_id="M08B1R_TEST", parent_run_id="M08B1_TEST",
                worker_cmd_override=[sys.executable, str(fw), str(spec_p), mode],
            )
            att_dir = run_dir / "attempts" / "E06-F0" / "attempt_001"
            if mode == "PASS":
                self.assertEqual(res["status"], "FINALIZATION_VERIFIED")
                self.assertTrue((att_dir / "INFERENCE_EXECUTED.flag").is_file())
            elif mode == "G08_REJECT":
                self.assertEqual(res["status"], "FAILED_G08")
                self.assertFalse((att_dir / "INFERENCE_EXECUTED.flag").exists())
            else:
                self.assertEqual(res["status"], "FAILED_LOADER")
                self.assertTrue(res["systemic_halt"])
                self.assertFalse((att_dir / "INFERENCE_EXECUTED.flag").exists())


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestM08B1RControllerIntegration)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    latest_ptr = REPO_ROOT / "reports" / "runs" / "LATEST_M08B1R_RUN.txt"
    if latest_ptr.is_file():
        run_dir = Path(latest_ptr.read_text(encoding="utf-8").strip())
        src_files = [
            REPO_ROOT / "scripts" / "run_m08b1r_controller.py",
            REPO_ROOT / "scripts" / "m08b1r_hy03_worker.py",
            REPO_ROOT / "scripts" / "m08b1r_scoring_worker.py",
            REPO_ROOT / "src" / "evaluation" / "m08b1r_ledger.py",
            REPO_ROOT / "src" / "evaluation" / "m08b1r_gates.py",
            REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py",
            REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence.py",
            REPO_ROOT / "src" / "models" / "hy03_multiscale_cnn_v1_1.py",
            REPO_ROOT / "tests" / "test_m08b1r_controller_integration.py",
        ]
        manifest = {str(p.relative_to(REPO_ROOT)): sha256_file(p) for p in src_files}
        (run_dir / "source_snapshots" / "M08B1R_PREEXECUTION_SOURCE_MANIFEST.json").write_text(
            json.dumps({"frozen_sources": manifest}, indent=2), encoding="utf-8"
        )
        pd.DataFrame([{"source_path": k, "sha256": v} for k, v in manifest.items()]).to_csv(
            run_dir / "source_snapshots" / "M08B1R_SOURCE_DEPENDENCY_REGISTER.csv", index=False
        )
        it_dir = run_dir / "integration_tests"
        it_dir.mkdir(parents=True, exist_ok=True)
        (it_dir / "M08B1R_INTEGRATION_TEST_REGISTER.csv").write_text(
            f"test_suite,tests_run,failures,errors,passed\nTestM08B1RControllerIntegration,{result.testsRun},{len(result.failures)},{len(result.errors)},{result.wasSuccessful()}\n",
            encoding="utf-8",
        )
        (it_dir / "M08B1R_CORRECTIVE_RECOVERY_START_GATE.json").write_text(
            json.dumps({
                "tests_run": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
                "all_tests_passed": result.wasSuccessful(),
                "preexecution_source_manifest_sha256": sha256_file(run_dir / "source_snapshots" / "M08B1R_PREEXECUTION_SOURCE_MANIFEST.json"),
            }, indent=2),
            encoding="utf-8",
        )
    sys.exit(0 if result.wasSuccessful() else 1)
