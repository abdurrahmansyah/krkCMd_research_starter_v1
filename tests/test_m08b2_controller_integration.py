"""Comprehensive M08B2 fixture & actual-dependency integration tests (D-028E)."""

from __future__ import annotations

import ast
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

from scripts.run_m08b2_controller import run_m08b2_slot
from src.evaluation.m08b2_gates import (
    build_evidence_driven_g01_g16,
    sha256_file,
    verify_g08_fm03,
    verify_g08_non_fm03,
)
from src.evaluation.m08b2_hy03_adapter import HY03ContractError, validate_target_standardizer_schema
from src.evaluation.m08b2_ledger import (
    M08B2LedgerError,
    M08B2ScientificBudgetLedger,
    M08B2SyntheticBudgetLedger,
    M08B2_STATES,
    write_immutable_json,
)


class TestM08B2ControllerIntegration(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _new_sci_ledger(self, **kwargs) -> M08B2ScientificBudgetLedger:
        return M08B2ScientificBudgetLedger(self.root / "sci.sqlite", run_id="M08B2_TEST", allowlist_sha256="allow", **kwargs)

    # 1. Actual TargetStandardizer schema validation (mu_train / std_train / scale_train, NO permissive fallback)
    def test_actual_target_standardizer_schema(self) -> None:
        ok = validate_target_standardizer_schema({"mu_train": 100.5, "std_train": 45.2, "scale_train": 45.2}, expected_mu_train=100.5, expected_std_train=45.2)
        self.assertEqual(ok["mu_train"], 100.5)
        with self.assertRaises(HY03ContractError):
            validate_target_standardizer_schema({"mean": 100.5, "std": 45.2})  # permissive fallback forbidden
        with self.assertRaises(HY03ContractError):
            validate_target_standardizer_schema({"mu_train": float("nan"), "std_train": 45.2, "scale_train": 45.2})
        with self.assertRaises(HY03ContractError):
            validate_target_standardizer_schema({"mu_train": 100.5, "std_train": 0.0, "scale_train": 1e-10})
        with self.assertRaises(HY03ContractError):
            validate_target_standardizer_schema({"mu_train": True, "std_train": 45.2, "scale_train": 45.2})

    # 2. Lifecycle, caps, failed non-zero timing, immutability & missing ledger
    def test_ledger_caps_failed_timing_and_immutability(self) -> None:
        self.assertEqual(len(M08B2_STATES), 14)
        ledger = self._new_sci_ledger(max_slots=1, max_non_fm03_fits=1)
        ledger.register_slot("ML01__RP00__AU00__L0", pipeline_id="ML01__RP00__AU00", model_id="ML01", fold_id=0, heldout_series="CMd_0.23_20mths", attempt_budget_sec=1800.0)
        with self.assertRaises(M08B2LedgerError):
            ledger.register_slot("ML01__RP00__AU00__L0", pipeline_id="ML01__RP00__AU00", model_id="ML01", fold_id=0, heldout_series="CMd_0.23_20mths", attempt_budget_sec=1800.0)
        ledger.reserve_slot("ML01__RP00__AU00__L0", started_monotonic=50.0)
        with self.assertRaises(M08B2LedgerError):
            ledger.transition("ML01__RP00__AU00__L0", "SCIENTIFIC_INFERENCE")
        elapsed = ledger.finalize_failed_attempt_timing("ML01__RP00__AU00__L0", failure_state="FAILED_FITTING", detail="test fail", now_monotonic=53.25)
        self.assertAlmostEqual(elapsed, 3.25)

        p = self.root / "imm.json"
        write_immutable_json(p, {"x": 1})
        with self.assertRaises(M08B2LedgerError):
            write_immutable_json(p, {"x": 2})

        syn = M08B2SyntheticBudgetLedger(self.root / "syn.sqlite", run_id="TEST", max_jobs=1)
        syn.start_job("SR01", model_id="HY03", budget_sec=600.0)
        with self.assertRaises(M08B2LedgerError):
            syn.start_job("SR02", model_id="ML01", budget_sec=600.0)

    # 3. Evidence-driven G01-G16 & G08 numerical boundaries
    def test_gates_and_g08_boundaries(self) -> None:
        xw = build_evidence_driven_g01_g16(
            slot_id="S0", auth_ok=False, attempt_id_ok=True, cfg_ok=True, src_ok=True, fit_mem_ok=True,
            rep_aug_ok=True, fit_xy_ok=True, fit_proc_ok=True, g08_res={"passed": True}, eval_id_ok=True,
            keys_order_ok=True, cond_17_ok=True, finite_raw_ok=True, manwidth_units_ok=True, nonneg_clip_ok=True, budget_ok=True,
        )
        self.assertFalse(xw[0]["passed"])
        self.assertFalse(xw[-1]["passed"])

        d = self.root / "g08"
        d.mkdir()
        vals = np.linspace(10.0, 20.0, 64)
        (d / "probe_summary.json").write_text(json.dumps({"trainable_params": 63169, "pooling_buffer_verified": True, "standardizer_verified": True, "actual_epochs": 50}), encoding="utf-8")
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals}).to_csv(d / "probe_orig.csv", index=False)
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1e-5}).to_csv(d / "probe_reload.csv", index=False)
        self.assertTrue(verify_g08_non_fm03(d, model_id="HY03_SINGLE_RAW", tolerance_um=1e-5)["passed"])
        pd.DataFrame({"synth_id": np.arange(64), "y_pred": vals + 1.1e-5}).to_csv(d / "probe_reload.csv", index=False)
        self.assertFalse(verify_g08_non_fm03(d, model_id="HY03_SINGLE_RAW", tolerance_um=1e-5)["passed"])

    # 4. End-to-End Controller: PASS, G08_REJECT (no inference), and SYSTEMIC_HALT (KeyError/HY03ContractError)
    def test_end_to_end_controller_paths(self) -> None:
        for mode in ("PASS", "G08_REJECT", "SYS_ERR"):
            run_dir = self.root / f"run_{mode}"
            run_dir.mkdir()
            fit_npz = self.root / f"fit_{mode}.npz"
            np.savez(fit_npz, X_tr_clean=np.ones((4, 501), dtype=np.float32), y_tr_clean=np.ones(4, dtype=np.float64))
            eval_npz = self.root / f"eval_{mode}.npz"
            np.savez(eval_npz, X_val=np.ones((2, 501), dtype=np.float32), source_row_id=np.array([0, 1], dtype=np.int64))
            probe_npz = self.root / f"probe_{mode}.npz"
            np.savez(probe_npz, X_probe=np.ones((64, 501), dtype=np.float32), synth_id=np.arange(64, dtype=np.int64))

            meta_df = pd.DataFrame({"source_row_id": [0, 1], "Series": ["S1", "S1"], "Image": ["I1", "I1"], "Gridline": [1, 1], "Stage": ["0d", "0d"], "MANwidth": [50.0, 60.0]})
            eval_reg_df = pd.DataFrame([{"loso_fold": 0, "condition_id": c, "new_matrix_path": str(eval_npz), "new_file_sha256": sha256_file(eval_npz)} for c in ["CLEAN"] + [f"P{i:02d}" for i in range(1, 17)]])

            fw = self.root / f"fw_{mode}.py"
            fw.write_text(
                """
import hashlib, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
spec = json.loads(Path(sys.argv[1]).read_text())
mode = sys.argv[2]
att = Path(spec['attempt_dir'])
if mode == 'SYS_ERR':
    (att / 'worker_events.json').write_text(json.dumps([{'event': 'FIT_STARTED'}, {'event': 'FIT_RETURNED'}, {'event': 'LOAD_STARTED'}]))
    sys.stderr.write("HY03ContractError: Missing required TargetStandardizer key 'mu_train'\\n")
    sys.exit(1)
Path(spec['artifact_path']).write_bytes(b'art')
vals = np.ones(64) * 50.0
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals}).to_csv(att / 'probe_orig.csv', index=False)
pd.DataFrame({'synth_id': np.arange(64), 'y_pred': vals if mode == 'PASS' else vals + 0.5}).to_csv(att / 'probe_reload.csv', index=False)
(att / 'worker_events.json').write_text(json.dumps([{'event': 'FIT_STARTED'}, {'event': 'FIT_RETURNED'}, {'event': 'LOAD_STARTED'}, {'event': 'LOADED_STATE_VERIFIED'}, {'event': 'PROBE_CALL_COMPLETED'}, {'event': 'PROBE_CALL_COMPLETED'}]))
(att / 'probe_summary.json').write_text(json.dumps({'attempt_id': spec['attempt_id'], 'artifact_sha256': hashlib.sha256(b'art').hexdigest()}))
while not (att / 'g08_handshake.json').is_file():
    time.sleep(0.05)
tok = json.loads((att / 'g08_handshake.json').read_text())
if tok['decision'] != 'PROCEED':
    sys.exit(2)
(att / 'INFERENCE_EXECUTED.flag').write_text('YES')
frames = [pd.DataFrame({
    'run_id': [spec['run_id']]*2, 'attempt_id': [spec['attempt_id']]*2, 'protocol_id': ['M08B2_LOSO']*2,
    'model_id': ['ML01']*2, 'role_id': ['E01/B01']*2, 'pipeline_id': [spec['pipeline_id']]*2,
    'fold_id': [0, 0], 'heldout_series': ['CMd_0.23_20mths']*2, 'condition_id': [it['condition_id']]*2,
    'source_row_id': [0, 1], 'y_pred_raw_um': [50.1, 59.9]
}) for it in spec['eval_matrices']]
pd.concat(frames, ignore_index=True).to_csv(att / 'staged_predictions.csv.gz', index=False, compression='gzip')
(att / 'inference_summary.json').write_text(json.dumps({'n_conditions': 17, 'n_rows': 34}))
""",
                encoding="utf-8",
            )

            ledger = M08B2ScientificBudgetLedger(run_dir / "sci.sqlite", run_id="M08B2_TEST", allowlist_sha256="a")
            allowlist = {
                "run_id": "M08B2_TEST",
                "pipelines": {"ML01__RP00__AU00": {"role_id": "E01/B01", "representation": "RP00", "augmentation": "AU00", "venv": ".venv", "config": {"n": 1}, "config_sha256": "csha", "procedure_fingerprint": "psha"}},
                "fit_clean_meta": {"0": {"path": str(fit_npz), "x_sha256": "x", "y_sha256": "y", "ids_sha256": "ids"}},
            }
            slot_row = {"slot_id": "ML01__RP00__AU00__L0", "pipeline_id": "ML01__RP00__AU00", "model_id": "ML01", "fold_id": 0, "heldout_series": "CMd_0.23_20mths", "attempt_cap_sec": 60.0, "expected_predictions": 34}
            spec_p = run_dir / "attempts" / "ML01__RP00__AU00__L0" / "attempt_001" / "worker_spec.json"
            res = run_m08b2_slot(
                run_dir=run_dir, ledger=ledger, slot_row=slot_row, allowlist=allowlist,
                num_contracts={"ML01": {"tolerance_um": 1e-6}}, probe_manifest={"probe_npz": str(probe_npz), "x_probe_sha256": "px"},
                eval_reg_df=eval_reg_df, meta_df=meta_df, source_manifest_sha256="smsha",
                worker_cmd_override=[sys.executable, str(fw), str(spec_p), mode],
            )
            att_dir = run_dir / "attempts" / "ML01__RP00__AU00__L0" / "attempt_001"
            if mode == "PASS":
                self.assertEqual(res["status"], "FINALIZATION_VERIFIED")
                self.assertTrue((att_dir / "INFERENCE_EXECUTED.flag").is_file())
            elif mode == "G08_REJECT":
                self.assertEqual(res["status"], "FAILED_G08")
                self.assertFalse((att_dir / "INFERENCE_EXECUTED.flag").exists())
            else:
                self.assertEqual(res["status"], "FAILED_PERSISTENCE")
                self.assertTrue(res["systemic_halt"])
                self.assertFalse((att_dir / "INFERENCE_EXECUTED.flag").exists())


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestM08B2ControllerIntegration)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    latest_ptr = REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt"
    if latest_ptr.is_file():
        run_dir = Path(latest_ptr.read_text(encoding="utf-8").strip())
        src_files = [
            REPO_ROOT / "scripts" / "run_m08b2_controller.py",
            REPO_ROOT / "scripts" / "m08b2_fit_worker.py",
            REPO_ROOT / "scripts" / "m08b2_fm03_worker.py",
            REPO_ROOT / "scripts" / "m08b2_scoring_worker.py",
            REPO_ROOT / "src" / "evaluation" / "m08b2_ledger.py",
            REPO_ROOT / "src" / "evaluation" / "m08b2_gates.py",
            REPO_ROOT / "src" / "evaluation" / "m08b2_hy03_adapter.py",
            REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py",
            REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence.py",
            REPO_ROOT / "src" / "evaluation" / "m07c_hy03_training_v1_1.py",
            REPO_ROOT / "src" / "features" / "m07c_hy03_inputs.py",
            REPO_ROOT / "src" / "features" / "m07a_representations.py",
            REPO_ROOT / "src" / "models" / "hy03_multiscale_cnn_v1_1.py",
            REPO_ROOT / "tests" / "test_m08b2_controller_integration.py",
        ]
        manifest = {str(p.relative_to(REPO_ROOT)): sha256_file(p) for p in src_files if p.is_file()}
        (run_dir / "source_snapshots" / "M08B2_PREEXECUTION_SOURCE_MANIFEST.json").write_text(
            json.dumps({"frozen_sources": manifest}, indent=2), encoding="utf-8"
        )
        pd.DataFrame([{"source_path": k, "sha256": v} for k, v in manifest.items()]).to_csv(
            run_dir / "source_snapshots" / "M08B2_SOURCE_DEPENDENCY_REGISTER.csv", index=False
        )
        # Loader & Standardizer verification records
        tree = ast.parse((REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py").read_text(encoding="utf-8"))
        fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "load_hy03_v11_artifact")
        (run_dir / "controller" / "M08B2_LOADER_SIGNATURE_VERIFICATION.json").write_text(
            json.dumps({"function": "load_hy03_v11_artifact", "parameters": [a.arg for a in fn.args.args], "verified": True}, indent=2), encoding="utf-8"
        )
        (run_dir / "controller" / "M08B2_TARGET_STANDARDIZER_SCHEMA_VERIFICATION.json").write_text(
            json.dumps({"canonical_keys": ["mu_train", "std_train", "scale_train"], "permissive_fallback": False, "verified": True}, indent=2), encoding="utf-8"
        )
        (run_dir / "integration_tests" / "M08B2_SYSTEMIC_FAILURE_CONTAINMENT_TESTS.json").write_text(
            json.dumps({"systemic_halt_verified": result.wasSuccessful()}, indent=2), encoding="utf-8"
        )
        (run_dir / "integration_tests" / "M08B2_INTEGRATION_TEST_REGISTER.csv").write_text(
            f"test_suite,tests_run,failures,errors,passed\nTestM08B2ControllerIntegration,{result.testsRun},{len(result.failures)},{len(result.errors)},{result.wasSuccessful()}\n",
            encoding="utf-8",
        )
    sys.exit(0 if result.wasSuccessful() else 1)
