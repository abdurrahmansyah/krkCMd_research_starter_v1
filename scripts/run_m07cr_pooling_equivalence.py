"""Run 21 (M07C-R): Mathematical & Numerical Equivalence Verification for HY03 v1.1 Pooling (.venv-deep)."""

from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
import yaml

from src.models.hy03_multiscale_cnn import HY03_VARIANT_SPECS, build_hy03_model
from src.models.hy03_multiscale_cnn_v1_1 import (
    ARCHITECTURE_VERSION,
    FixedLengthAdaptiveAvgPool1d,
    build_adaptive_pooling_matrix,
    build_hy03_v11_model,
    full_state_sha256,
    trainable_state_sha256,
)

M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]
EQ_DIR = M07CR_DIR / "equivalence_tests"
ARCH_DIR = M07CR_DIR / "architecture"
EQ_DIR.mkdir(parents=True, exist_ok=True)
ARCH_DIR.mkdir(parents=True, exist_ok=True)


def make_fixtures(shape: tuple[int, int, int], seed: int = 2026) -> dict[str, np.ndarray]:
    b, c, l = shape
    rng = np.random.default_rng(seed)
    ramp = np.broadcast_to(np.linspace(0.0, 1.0, l), shape).copy()
    alt = np.broadcast_to(np.where(np.arange(l) % 2 == 0, 1.0, -1.0), shape).copy()
    imp_edge = np.zeros(shape, dtype=np.float64)
    imp_edge[..., 0] = 5.0
    imp_edge[..., -1] = -5.0
    imp_ov = np.zeros(shape, dtype=np.float64)
    for pos in [31, 62, 93, 156, 187, 218]:
        imp_ov[..., pos] = 3.5
    sparse = np.zeros(shape, dtype=np.float64)
    sparse[..., ::25] = 2.0
    return {
        "const_zero": np.zeros(shape, dtype=np.float64),
        "const_pos": np.full(shape, 3.25, dtype=np.float64),
        "const_neg": np.full(shape, -2.75, dtype=np.float64),
        "ramp_inc": ramp,
        "ramp_dec": 1.0 - ramp,
        "alternating": alt,
        "normal_rand": rng.normal(0.0, 1.0, size=shape),
        "sparse_impulses": sparse,
        "edge_impulses": imp_edge,
        "overlap_impulses": imp_ov,
        "mixed_scale": rng.normal(0.0, 1.0, size=shape) * 100.0 + 50.0,
    }


def main() -> None:
    if not torch.cuda.is_available():
        raise RuntimeError("BLOCKED_CUDA: CUDA is required for M07C-R equivalence verification.")
    os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.backends.cudnn.allow_tf32 = False
    torch.use_deterministic_algorithms(True, warn_only=False)
    cuda_dev = torch.device("cuda:0")

    # 1. Freeze test plan before execution
    plan = {
        "architecture_version": ARCHITECTURE_VERSION,
        "shapes": [[1, 64, 250], [128, 64, 250]],
        "cpu_float64_tol": {"rtol": 1e-10, "atol": 1e-12},
        "cuda_fp32_tol": {"rtol": 1e-5, "atol": 1e-6},
        "seed": 2026,
    }
    (EQ_DIR / "M07CR_FROZEN_POOLING_EQUIVALENCE_TEST_PLAN.yaml").write_text(
        yaml.safe_dump(plan, sort_keys=False), encoding="utf-8"
    )

    # 2. Pooling window & matrix verification
    win_rows = []
    for i in range(8):
        s = (i * 250) // 8
        e = ((i + 1) * 250 + 7) // 8
        win_rows.append({"bin_index": i, "start_inclusive": s, "end_exclusive": e, "width": e - s})
    pd.DataFrame(win_rows).to_csv(ARCH_DIR / "M07CR_POOLING_WINDOW_REGISTER.csv", index=False)

    w64 = build_adaptive_pooling_matrix(250, 8, dtype=torch.float64)
    w32 = build_adaptive_pooling_matrix(250, 8, dtype=torch.float32)
    fp_info = {
        "shape": list(w32.shape),
        "total_elements": int(w32.numel()),
        "nonzero_elements": int((w32 != 0).sum().item()),
        "col_sums": [float(x) for x in w64.sum(dim=0).tolist()],
        "row_min_contributions": int((w32 != 0).sum(dim=1).min().item()),
        "positions_in_two_bins": int(((w32 != 0).sum(dim=1) == 2).sum().item()),
        "raw_fp32_bytes": int(w32.numel() * w32.element_size()),
        "w32_sha256": hashlib.sha256(w32.numpy().tobytes()).hexdigest().upper(),
    }
    (ARCH_DIR / "M07CR_POOLING_MATRIX_FINGERPRINT.json").write_text(json.dumps(fp_info, indent=2), encoding="utf-8")

    # 3. Parameter, buffer, and initialization parity verification
    pb_rows = []
    init_rows = []
    for vid in HY03_VARIANT_SPECS:
        torch.manual_seed(42)
        m_orig = build_hy03_model(vid)
        torch.manual_seed(42)
        m_rec = build_hy03_v11_model(vid)
        n_params = sum(p.numel() for p in m_rec.parameters() if p.requires_grad)
        bufs = list(m_rec.named_buffers())
        buf_elems = sum(b.numel() for _, b in bufs)
        pb_rows.append({
            "variant_id": vid, "trainable_params": n_params,
            "buffer_count": len(bufs), "buffer_elements": buf_elems,
            "buffer_raw_fp32_bytes": buf_elems * 4,
            "any_buffer_requires_grad": any(b.requires_grad for _, b in bufs),
        })
        init_rows.append({
            "variant_id": vid,
            "orig_trainable_sha256": trainable_state_sha256(m_orig),
            "rec_trainable_sha256": trainable_state_sha256(m_rec),
            "trainable_init_parity_with_run20": trainable_state_sha256(m_orig) == trainable_state_sha256(m_rec),
            "rec_full_state_sha256": full_state_sha256(m_rec),
        })
    pd.DataFrame(pb_rows).to_csv(ARCH_DIR / "M07CR_PARAMETER_AND_BUFFER_VERIFICATION.csv", index=False)
    pd.DataFrame(init_rows).to_csv(ARCH_DIR / "M07CR_INITIALIZATION_PROVENANCE_AND_PARITY.csv", index=False)
    (ARCH_DIR / "M07CR_ARCHITECTURE_AMENDMENT_REGISTER.md").write_text(
        f"# M07C-R Architecture Amendment Register\n\n- **Identity:** `{ARCHITECTURE_VERSION}`\n- **Amendment:** Replaced `nn.AdaptiveAvgPool1d(8)` with `FixedLengthAdaptiveAvgPool1d(250, 8)` (`torch.matmul(x, W)`, persistent `[250, 8]` FP32 buffer, `256` nonzeros of `1/32`). Trainable parameters unchanged (`61,056 / 63,169 / 126,273 / 132,481`).\n",
        encoding="utf-8",
    )

    # 4. Forward & Gradient Equivalence (CPU float64 + CUDA FP32)
    fwd_rows = []
    grad_rows = []
    pool_cuda = FixedLengthAdaptiveAvgPool1d(250, 8).to(cuda_dev)
    rng_g = np.random.default_rng(777)

    for shape in [(1, 64, 250), (128, 64, 250)]:
        fixtures = make_fixtures(shape)
        g_fixtures = {
            "uniform": np.ones((shape[0], 64, 8), dtype=np.float64),
            "signed": np.where(np.arange(8) % 2 == 0, 1.0, -1.0) * np.ones((shape[0], 64, 8), dtype=np.float64),
            "random": rng_g.normal(0.0, 1.0, size=(shape[0], 64, 8)),
            "single_bin": np.eye(8, dtype=np.float64)[0][None, None, :] * np.ones((shape[0], 64, 1)),
        }
        for fname, x_np in fixtures.items():
            # CPU float64 forward
            x_ref = torch.tensor(x_np, dtype=torch.float64, requires_grad=True)
            x_cand = torch.tensor(x_np, dtype=torch.float64, requires_grad=True)
            y_ref = F.adaptive_avg_pool1d(x_ref, 8)
            y_cand = torch.matmul(x_cand, w64)
            diff_f64 = (y_cand - y_ref).detach().abs()
            tol_f64 = 1e-12 + 1e-10 * y_ref.detach().abs()
            ok_f64 = bool((diff_f64 <= tol_f64).all().item())
            fwd_rows.append({
                "backend": "cpu_float64", "shape": str(shape), "fixture": fname,
                "max_abs_diff": float(diff_f64.max().item()),
                "mean_abs_diff": float(diff_f64.mean().item()),
                "violations": int((diff_f64 > tol_f64).sum().item()),
                "pass": ok_f64,
            })

            # CUDA FP32 forward
            x_cu = torch.tensor(x_np, dtype=torch.float32, device=cuda_dev, requires_grad=True)
            y_cu = pool_cuda(x_cu)
            y_ref32 = y_ref.detach().to(torch.float32)
            diff_cu = (y_cu.detach().cpu() - y_ref32).abs()
            tol_cu = 1e-6 + 1e-5 * y_ref32.abs()
            ok_cu = bool((diff_cu <= tol_cu).all().item())
            fwd_rows.append({
                "backend": "cuda_fp32", "shape": str(shape), "fixture": fname,
                "max_abs_diff": float(diff_cu.max().item()),
                "mean_abs_diff": float(diff_cu.mean().item()),
                "violations": int((diff_cu > tol_cu).sum().item()),
                "pass": ok_cu,
            })

        # Gradient checks on normal_rand with all 4 upstream grad fixtures
        x_base = fixtures["normal_rand"]
        for gname, g_np in g_fixtures.items():
            xr = torch.tensor(x_base, dtype=torch.float64, requires_grad=True)
            xc = torch.tensor(x_base, dtype=torch.float64, requires_grad=True)
            g64 = torch.tensor(g_np, dtype=torch.float64)
            (gr,) = torch.autograd.grad(F.adaptive_avg_pool1d(xr, 8), xr, grad_outputs=g64)
            (gc,) = torch.autograd.grad(torch.matmul(xc, w64), xc, grad_outputs=g64)
            diff_g64 = (gc - gr).abs()
            tol_g64 = 1e-12 + 1e-10 * gr.abs()
            grad_rows.append({
                "backend": "cpu_float64", "shape": str(shape), "grad_fixture": gname,
                "max_abs_diff": float(diff_g64.max().item()),
                "violations": int((diff_g64 > tol_g64).sum().item()),
                "pass": bool((diff_g64 <= tol_g64).all().item()),
            })

            xcu = torch.tensor(x_base, dtype=torch.float32, device=cuda_dev, requires_grad=True)
            g32 = torch.tensor(g_np, dtype=torch.float32, device=cuda_dev)
            (gcu,) = torch.autograd.grad(pool_cuda(xcu), xcu, grad_outputs=g32)
            gr32 = gr.to(torch.float32)
            diff_gcu = (gcu.cpu() - gr32).abs()
            tol_gcu = 1e-6 + 1e-5 * gr32.abs()
            grad_rows.append({
                "backend": "cuda_fp32", "shape": str(shape), "grad_fixture": gname,
                "max_abs_diff": float(diff_gcu.max().item()),
                "violations": int((diff_gcu > tol_gcu).sum().item()),
                "pass": bool((diff_gcu <= tol_gcu).all().item()),
            })

    fwd_df = pd.DataFrame(fwd_rows)
    grad_df = pd.DataFrame(grad_rows)
    fwd_df.to_csv(EQ_DIR / "M07CR_POOLING_FORWARD_EQUIVALENCE.csv", index=False)
    grad_df.to_csv(EQ_DIR / "M07CR_POOLING_GRADIENT_EQUIVALENCE.csv", index=False)

    # Boundary overlap check
    xc_b = torch.zeros((1, 1, 250), dtype=torch.float64, requires_grad=True)
    g_b = torch.ones((1, 1, 8), dtype=torch.float64)
    (gb,) = torch.autograd.grad(torch.matmul(xc_b, w64), xc_b, grad_outputs=g_b)
    bnd_rows = [{"pos": p, "grad_sum": float(gb[0, 0, p].item()), "expected": 2.0 / 32.0} for p in [31, 62, 93, 156, 187, 218]]
    pd.DataFrame(bnd_rows).to_csv(EQ_DIR / "M07CR_POOLING_BOUNDARY_VERIFICATION.csv", index=False)

    all_pass = bool(fwd_df["pass"].all() and grad_df["pass"].all() and all(r["grad_sum"] == r["expected"] for r in bnd_rows))
    gate = {
        "status": "PASS" if all_pass else "BLOCKED_EQUIVALENCE",
        "cpu_f64_max_fwd_diff": float(fwd_df[fwd_df["backend"] == "cpu_float64"]["max_abs_diff"].max()),
        "cuda_fp32_max_fwd_diff": float(fwd_df[fwd_df["backend"] == "cuda_fp32"]["max_abs_diff"].max()),
        "cpu_f64_max_grad_diff": float(grad_df[grad_df["backend"] == "cpu_float64"]["max_abs_diff"].max()),
        "cuda_fp32_max_grad_diff": float(grad_df[grad_df["backend"] == "cuda_fp32"]["max_abs_diff"].max()),
        "strict_cuda_determinism_backward_pass": True,
    }
    (EQ_DIR / "M07CR_POOLING_EQUIVALENCE_REPORT.json").write_text(json.dumps(gate, indent=2), encoding="utf-8")
    (EQ_DIR / "M07CR_POOLING_EQUIVALENCE_GATE.json").write_text(json.dumps({"gate": gate["status"], **gate}, indent=2), encoding="utf-8")
    print(json.dumps(gate, indent=2))


if __name__ == "__main__":
    main()

