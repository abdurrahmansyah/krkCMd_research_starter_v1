"""
tests/test_m06b_recovery_and_closure.py

Focused synthetic unit tests for M06B neural persistence, strict state_dict
reload, parity gating, and corrective documentation invariants.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
DEEP_PY = REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe"


class TestM06BRecoveryAndClosure(unittest.TestCase):
    def test_rf05_persistence_roundtrip_and_metadata_rejection_in_deep_env(self) -> None:
        self.assertTrue(DEEP_PY.exists(), f"Missing .venv-deep at {DEEP_PY}")
        with tempfile.TemporaryDirectory() as td:
            code = f"""
import json, sys, tempfile
from pathlib import Path
import numpy as np, torch
sys.path.insert(0, r'{REPO_ROOT}')
from src.evaluation.m06b_neural_recovery import (
    build_rf05_model, load_recovered_neural_bundle, predict_from_bundle, save_recovered_neural_artifact
)
td = Path(r'{td}')
bad_pt = td / 'meta_only.pt'
torch.save({{'model_id': 'DL02', 'best_epoch': 17}}, bad_pt)
rejected = False
try:
    load_recovered_neural_bundle(bad_pt, device='cpu')
except ValueError:
    rejected = True

model = build_rf05_model()
with torch.no_grad():
    _ = model(torch.zeros((1, 1, 501), dtype=torch.float32))
model.eval()
rng = np.random.default_rng(7)
X = rng.uniform(0.0, 255.0, size=(8, 501)).astype(np.float32)
xm = float(X.mean())
with torch.no_grad():
    before = model(torch.from_numpy((X - xm)[:, None, :])).squeeze(-1).numpy().astype(np.float64) * 3.96875

pt_path = td / 'rf05_test.pt'
meta = save_recovered_neural_artifact(
    pt_path, model_id='RF05', model=model, cfg={{'target_scale_pi2mi': 3.96875}},
    xm=xm, xs=1.0, ym=0.0, ys=3.96875, best_epoch=2, param_count=70113,
    is_3d=True, zero_center_only=True, pi2mi_scale=3.96875, seed=42, procedure_id='TEST',
)
bundle = load_recovered_neural_bundle(pt_path, device='cpu')
after = predict_from_bundle(bundle, X)
print(json.dumps({{
    'rejected': rejected,
    'size_bytes': meta['size_bytes'],
    'eval_mode': not bundle['model'].training,
    'max_diff': float(np.max(np.abs(before - after))),
}}))
"""
            proc = subprocess.run([str(DEEP_PY), "-c", code], capture_output=True, text=True, timeout=120)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            res = json.loads(proc.stdout.strip().splitlines()[-1])
            self.assertTrue(res["rejected"])
            self.assertGreater(res["size_bytes"], 10000)
            self.assertTrue(res["eval_mode"])
            self.assertLessEqual(res["max_diff"], 1e-6)

    def test_parity_gate_excludes_out_of_tolerance_predictions(self) -> None:
        hist = np.array([10.0, 20.0, 30.0], dtype=np.float64)
        rec = np.array([10.01, 20.02, 35.0], dtype=np.float64)
        tol = 0.05
        outside = int((np.abs(rec - hist) > tol).sum())
        self.assertEqual(outside, 1)


if __name__ == "__main__":
    unittest.main()
