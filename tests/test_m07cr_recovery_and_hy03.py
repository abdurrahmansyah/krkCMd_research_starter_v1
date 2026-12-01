"""Focused M07C-R unit tests: pooling equivalence, v1.1 architecture, governance, and recomputation."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F

from src.models.hy03_multiscale_cnn import EXPECTED_PARAM_COUNTS, HY03_VARIANT_SPECS
from src.models.hy03_multiscale_cnn_v1_1 import (
    FixedLengthAdaptiveAvgPool1d,
    build_adaptive_pooling_matrix,
    build_hy03_v11_model,
    trainable_state_sha256,
)

ROOT = Path(__file__).resolve().parents[1]
M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]


class TestM07CRRecoveryAndHY03(unittest.TestCase):
    def test_pooling_matrix_contract_and_cpu_equivalence(self) -> None:
        w = build_adaptive_pooling_matrix(250, 8, dtype=torch.float64)
        self.assertEqual(tuple(w.shape), (250, 8))
        self.assertEqual(int((w != 0).sum().item()), 256)
        self.assertEqual(int(((w != 0).sum(dim=1) == 2).sum().item()), 6)
        np.testing.assert_allclose(w.sum(dim=0).numpy(), np.ones(8), rtol=1e-12, atol=1e-12)

        x = torch.randn((4, 64, 250), dtype=torch.float64, requires_grad=True)
        y_ref = F.adaptive_avg_pool1d(x, 8)
        y_cand = torch.matmul(x, w)
        np.testing.assert_allclose(y_cand.detach().numpy(), y_ref.detach().numpy(), rtol=1e-10, atol=1e-12)

    def test_v11_params_buffers_and_init_parity(self) -> None:
        for vid, exp_p in EXPECTED_PARAM_COUNTS.items():
            m = build_hy03_v11_model(vid)
            self.assertEqual(sum(p.numel() for p in m.parameters() if p.requires_grad), exp_p)
            bufs = list(m.named_buffers())
            exp_bufs = 1 if vid in {"HY03-V01", "HY03-V02", "HY03-V03"} else 2
            self.assertEqual(len(bufs), exp_bufs)
            self.assertTrue(all(not b.requires_grad and b.shape == (250, 8) for _, b in bufs))

        torch.manual_seed(42)
        m1 = build_hy03_v11_model("HY03-V01")
        torch.manual_seed(42)
        m2 = build_hy03_v11_model("HY03-V02")
        self.assertEqual(trainable_state_sha256(m1), trainable_state_sha256(m2))

    def test_m07cr_acceptance_and_recomputation(self) -> None:
        gate = json.loads((M07CR_DIR / "equivalence_tests" / "M07CR_POOLING_EQUIVALENCE_GATE.json").read_text())
        self.assertEqual(gate["gate"], "PASS")
        acc = pd.read_csv(M07CR_DIR / "execution" / "M07CR_SCIENTIFIC_ACCEPTANCE_GATE_RESULTS.csv")
        self.assertEqual(len(acc), 18)
        self.assertTrue(bool(acc["accepted"].all()))
        rec = json.loads((M07CR_DIR / "verification" / "M07CR_INDEPENDENT_METRIC_RECOMPUTATION.json").read_text())
        self.assertEqual(rec["status"], "PASS")
        self.assertEqual(rec["total_new_rows"], 1246032)


if __name__ == "__main__":
    unittest.main()
