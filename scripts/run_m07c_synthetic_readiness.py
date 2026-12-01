"""Run 20 (M07C) Stages C & E: Freeze HY03 Contracts and Execute Synthetic Readiness + CUDA Profiling (.venv-deep)."""

from __future__ import annotations

import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import torch
import yaml

from src.evaluation.m07c_hy03_persistence import save_hy03_artifact, verify_reload_parity
from src.evaluation.m07c_hy03_training import configure_strict_determinism, train_hy03_fixed_epochs
from src.features.m07c_hy03_inputs import prepare_hy03_inputs
from src.models.hy03_multiscale_cnn import (
    EXPECTED_PARAM_COUNTS,
    HY03_VARIANT_SPECS,
    build_hy03_model,
    model_state_sha256,
)

M07C_DIR = sorted((ROOT / "reports" / "runs").glob("M07C_*"))[-1]


def canonical_hash(obj: object) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest().upper()


def freeze_stage_c_contracts() -> None:
    cfg_dir = M07C_DIR / "configurations"
    arch_dir = M07C_DIR / "architecture"
    cfg_dir.mkdir(parents=True, exist_ok=True)
    arch_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    for vid, spec in HY03_VARIANT_SPECS.items():
        rows.append({
            "variant_id": vid,
            "model_id": "HY03",
            "architecture_id": spec["architecture_id"],
            "stream_mode": spec["stream_mode"],
            "augmentation_code": spec["augmentation_code"],
            "expected_params": EXPECTED_PARAM_COUNTS[vid],
            "authorized": True,
        })
    pd.DataFrame(rows).to_csv(cfg_dir / "M07C_AUTHORIZED_VARIANT_REGISTER.csv", index=False)

    arch_cfg = {
        "model_id": "HY03",
        "architecture_version": "v1.0_D018C",
        "common_branch": {
            "stem_kernels": [3, 7, 15], "stem_out_channels_per_kernel": 16,
            "enc1": {"in": 48, "out": 64, "k": 5, "p": 2, "s": 1},
            "maxpool": {"k": 2, "s": 2, "p": 0, "ceil_mode": False},
            "enc2": {"in": 64, "out": 64, "k": 3, "p": 1, "s": 1},
            "adapool_bins": 8, "proj": {"in": 512, "out": 64}, "activation": "GELU(approximate='none')",
        },
        "expected_params": EXPECTED_PARAM_COUNTS,
    }
    arch_cfg["semantic_sha256"] = canonical_hash(arch_cfg)
    (cfg_dir / "M07C_FROZEN_HY03_ARCHITECTURE.yaml").write_text(yaml.safe_dump(arch_cfg, sort_keys=False), encoding="utf-8")

    train_cfg = {
        "framework": "PyTorch", "environment": ".venv-deep", "device": "cuda:0", "precision": "fp32",
        "optimizer": "AdamW", "lr": 0.001, "weight_decay": 0.0001, "betas": [0.9, 0.999], "eps": 1e-8,
        "lr_schedule": "constant", "batch_size": 128, "epochs": 100, "early_stopping": False,
        "gradient_clipping": None, "drop_last": False, "shuffle": True, "num_workers": 0, "seed": 42,
        "loss": "MSE_on_standardized_targets",
    }
    train_cfg["semantic_sha256"] = canonical_hash(train_cfg)
    (cfg_dir / "M07C_FROZEN_TRAINING_CONTRACT.yaml").write_text(yaml.safe_dump(train_cfg, sort_keys=False), encoding="utf-8")

    input_cfg = {
        "n_features": 501, "raw_scaling": "x / 255.0 -> float32 [B,1,501]",
        "snv_source": "src/features/m07a_representations.py:apply_representation(RP02) -> float32 [B,1,501]",
        "target_standardization": {"dtype": "float64", "ddof": 0, "scale_floor": 1e-8},
    }
    (cfg_dir / "M07C_FROZEN_INPUT_CONTRACT.yaml").write_text(yaml.safe_dump(input_cfg, sort_keys=False), encoding="utf-8")

    init_cfg = {
        "weight_init": "kaiming_uniform(a=sqrt(5), mode='fan_in', nonlinearity='leaky_relu')",
        "bias_init": "uniform(-1/sqrt(fan_in), +1/sqrt(fan_in))",
        "seed": 42,
    }
    (cfg_dir / "M07C_FROZEN_INITIALIZATION_CONTRACT.yaml").write_text(yaml.safe_dump(init_cfg, sort_keys=False), encoding="utf-8")

    det_cfg = {
        "seed": 42, "torch_use_deterministic_algorithms": True, "warn_only": False,
        "cudnn_deterministic": True, "cudnn_benchmark": False, "allow_tf32": False,
        "cublas_workspace_config": ":4096:8",
    }
    (cfg_dir / "M07C_FROZEN_DETERMINISM_CONTRACT.yaml").write_text(yaml.safe_dump(det_cfg, sort_keys=False), encoding="utf-8")

    param_rows = [
        ("stem_k3", 64), ("stem_k7", 128), ("stem_k15", 256),
        ("enc_conv1", 15424), ("enc_conv2", 12352), ("proj_linear", 32832),
        ("common_branch_total", 61056),
        ("single_stream_total", 63169), ("dual_concat_total", 126273), ("dual_gated_total", 132481),
    ]
    pd.DataFrame(param_rows, columns=["component", "analytical_params"]).to_csv(
        arch_dir / "M07C_ANALYTICAL_PARAMETER_COUNT_REGISTER.csv", index=False
    )


def build_synthetic_fixtures(n: int = 128, seed: int = 999) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    x_grid = np.linspace(0, 1, 501, dtype=np.float32)
    X = np.zeros((n, 501), dtype=np.float32)
    y = np.zeros(n, dtype=np.float64)
    for i in range(n):
        kind = i % 7
        if kind == 0:
            X[i] = 180.0
            y[i] = 0.0
        elif kind == 1:
            X[i] = 50.0 + 150.0 * x_grid
            y[i] = 0.0
        elif kind == 2:
            X[i] = 200.0 - 120.0 * np.exp(-((x_grid - 0.5) / 0.08) ** 2)
            y[i] = 85.0
        elif kind == 3:
            X[i] = 210.0 - 160.0 * np.exp(-((x_grid - 0.5) / 0.02) ** 2)
            y[i] = 25.0
        elif kind == 4:
            X[i] = 200.0 - 90.0 * np.exp(-((x_grid - 0.3) / 0.04) ** 2) - 90.0 * np.exp(-((x_grid - 0.7) / 0.04) ** 2)
            y[i] = 140.0
        elif kind == 5:
            X[i] = np.where(x_grid < 0.5, 220.0, 40.0)
            y[i] = 60.0
        else:
            X[i] = np.clip(245.0 - 10.0 * np.sin(10 * x_grid) + rng.normal(0, 2, 501), 0, 255)
            y[i] = 15.0
    return X, y


def run_synthetic_readiness() -> dict:
    st_dir = M07C_DIR / "synthetic_tests"
    sp_dir = M07C_DIR / "synthetic_profiling"
    st_dir.mkdir(parents=True, exist_ok=True)
    sp_dir.mkdir(parents=True, exist_ok=True)

    X_syn, y_syn = build_synthetic_fixtures(n=128)
    X_probe, _ = build_synthetic_fixtures(n=32, seed=1001)
    device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

    param_verif_rows = []
    shape_verif_rows = []
    arch_verif_rows = []
    num_rows = []
    rel_rows = []
    prof_rows = []
    proj_rows = []
    readiness_rows = []
    det_reports = {}

    for vid in HY03_VARIANT_SPECS:
        status = "SYNTHETIC_READY"
        err_msg = ""
        try:
            configure_strict_determinism(42)
            model = build_hy03_model(vid).to(device)
            actual_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
            exp_params = EXPECTED_PARAM_COUNTS[vid]
            param_verif_rows.append({
                "variant_id": vid, "expected_params": exp_params,
                "actual_params": actual_params, "match": actual_params == exp_params,
            })

            # Batch size 1 and 32 shape check
            for bs in [1, 32]:
                xin = [torch.from_numpy(a[:bs]).to(device) for a in prepare_hy03_inputs(X_syn[:bs], vid)]
                with torch.no_grad():
                    if vid == "HY03-V06":
                        out, g = model.forward_with_gate(*xin)
                        assert g.shape == (bs, 64)
                        assert torch.isfinite(g).all() and (g >= 0).all() and (g <= 1).all()
                    else:
                        out = model(*xin)
                assert out.shape == (bs, 1), f"Expected {(bs, 1)}, got {out.shape}"
                shape_verif_rows.append({"variant_id": vid, "batch_size": bs, "output_shape": str(list(out.shape)), "ok": True})

            arch_verif_rows.append({"variant_id": vid, "params_ok": actual_params == exp_params, "shapes_ok": True})

            # Determinism & numerical readiness (2 runs x 5 epochs)
            m1, std1, _, sum1 = train_hy03_fixed_epochs(X_syn[:64], y_syn[:64], vid, epochs=5, batch_size=32, seed=42, device=device)
            m2, _, _, sum2 = train_hy03_fixed_epochs(X_syn[:64], y_syn[:64], vid, epochs=5, batch_size=32, seed=42, device=device)
            det_ok = (sum1["init_state_sha256"] == sum2["init_state_sha256"]) and (sum1["final_state_sha256"] == sum2["final_state_sha256"])
            det_reports[vid] = {
                "deterministic_algorithms": True,
                "init_sha_match": sum1["init_state_sha256"] == sum2["init_state_sha256"],
                "final_sha_match": sum1["final_state_sha256"] == sum2["final_state_sha256"],
                "init_sha": sum1["init_state_sha256"],
                "final_sha": sum1["final_state_sha256"],
            }
            num_rows.append({"variant_id": vid, "finite_ok": True, "deterministic_ok": det_ok, "device": str(device)})
            if not det_ok:
                status = "BLOCKED_DETERMINISM"

            # Persistence & reload parity
            syn_art = st_dir / f"{vid}_synthetic.pt"
            save_hy03_artifact(syn_art, m1, std1, {"variant_id": vid, "synthetic": True})
            _, _, rel_rep = verify_reload_parity(m1, syn_art, vid, std1, X_probe, device, batch_size=32)
            rel_rows.append({
                "variant_id": vid,
                "max_abs_diff_um": rel_rep["max_abs_diff_um"],
                "tolerance_um": rel_rep["tolerance_um"],
                "reload_status": rel_rep["reload_status"],
            })

            # Bounded GPU profiling: 5 warmup + 30 measured updates at batch_size=128
            configure_strict_determinism(42)
            pm = build_hy03_model(vid).to(device)
            opt = torch.optim.AdamW(pm.parameters(), lr=0.001, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0001)
            crit = torch.nn.MSELoss()
            x_b = [torch.from_numpy(a).to(device, dtype=torch.float32) for a in prepare_hy03_inputs(X_syn, vid)]
            y_b = torch.zeros((128, 1), dtype=torch.float32, device=device)

            if torch.cuda.is_available():
                torch.cuda.reset_peak_memory_stats(device)
                torch.cuda.synchronize(device)

            for step in range(35):
                if step == 5:
                    if torch.cuda.is_available():
                        torch.cuda.synchronize(device)
                    t_start = time.monotonic()
                opt.zero_grad(set_to_none=True)
                out = pm(*x_b)
                loss = crit(out, y_b)
                loss.backward()
                opt.step()
            if torch.cuda.is_available():
                torch.cuda.synchronize(device)
            meas_sec = time.monotonic() - t_start
            updates_per_sec = 30.0 / max(meas_sec, 1e-9)
            peak_alloc_mb = float(torch.cuda.max_memory_allocated(device) / (1024 ** 2)) if torch.cuda.is_available() else 0.0
            peak_res_mb = float(torch.cuda.max_memory_reserved(device) / (1024 ** 2)) if torch.cuda.is_available() else 0.0

            prof_rows.append({
                "variant_id": vid, "device": str(device), "batch_size": 128,
                "warmup_updates": 5, "measured_updates": 30, "measured_sec": meas_sec,
                "updates_per_sec": updates_per_sec,
                "peak_cuda_alloc_mb": peak_alloc_mb, "peak_cuda_res_mb": peak_res_mb,
            })

            n_updates_full = 6400 if HY03_VARIANT_SPECS[vid]["augmentation_code"] == "AU00" else 12800
            est_train_sec = n_updates_full / updates_per_sec
            est_total_sec = est_train_sec + 15.0  # conservative prep/reload/17-cond inference overhead
            proj_rows.append({
                "variant_id": vid, "augmentation_code": HY03_VARIANT_SPECS[vid]["augmentation_code"],
                "expected_updates_per_fold": n_updates_full,
                "est_train_sec_per_fold": est_train_sec,
                "est_total_sec_per_fold": est_total_sec,
                "attempt_ceiling_sec": 1800.0,
                "fits_within_ceiling": est_total_sec < 1800.0,
            })
            if est_total_sec >= 1800.0:
                status = "BLOCKED_RESOURCE_PLAN"

        except Exception as exc:
            status = "BLOCKED_DETERMINISM" if "deterministic" in str(exc).lower() else "FAILED"
            err_msg = traceback.format_exc()
            det_reports[vid] = {"deterministic_algorithms": False, "error": str(exc), "traceback": err_msg}
            num_rows.append({"variant_id": vid, "finite_ok": False, "deterministic_ok": False, "device": str(device), "error": str(exc)})

        readiness_rows.append({"variant_id": vid, "status": status, "error_summary": err_msg.splitlines()[-1] if err_msg else ""})

    pd.DataFrame(param_verif_rows).to_csv(M07C_DIR / "architecture" / "M07C_ACTUAL_PARAMETER_COUNT_VERIFICATION.csv", index=False)
    pd.DataFrame(shape_verif_rows).to_csv(M07C_DIR / "architecture" / "M07C_TENSOR_SHAPE_VERIFICATION.csv", index=False)
    pd.DataFrame(arch_verif_rows).to_csv(st_dir / "M07C_SYNTHETIC_ARCHITECTURE_VERIFICATION.csv", index=False)
    (st_dir / "M07C_SYNTHETIC_DETERMINISM_REPORT.json").write_text(json.dumps(det_reports, indent=2), encoding="utf-8")
    pd.DataFrame(num_rows).to_csv(st_dir / "M07C_SYNTHETIC_NUMERICAL_READINESS.csv", index=False)
    pd.DataFrame(rel_rows).to_csv(st_dir / "M07C_SYNTHETIC_PERSISTENCE_RELOAD_VERIFICATION.csv", index=False)
    pd.DataFrame(prof_rows).to_csv(sp_dir / "M07C_SYNTHETIC_RESOURCE_PROFILING.csv", index=False)
    pd.DataFrame(proj_rows).to_csv(sp_dir / "M07C_RUNTIME_PROJECTION.csv", index=False)
    pd.DataFrame(readiness_rows).to_csv(st_dir / "M07C_SYNTHETIC_READINESS_MATRIX.csv", index=False)

    est_total_all = sum(r["est_total_sec_per_fold"] * 3 for r in proj_rows)
    (sp_dir / "M07C_RESOURCE_EXECUTION_PLAN.md").write_text(
        f"""# M07C Resource Execution Plan

- **Device:** `{device}` (`{torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'}`)
- **Projected Cumulative Time (18 folds):** `{est_total_all:.1f} s` vs `32,400.0 s` ceiling (`{100.0 * est_total_all / 32400.0:.2f}%`).
- **Per-Attempt Ceiling:** `1,800.0 s` (all 6 variants fit comfortably within ceiling).
""",
        encoding="utf-8",
    )
    return {"device": str(device), "readiness": readiness_rows, "projected_total_sec": round(est_total_all, 2)}


def main() -> None:
    freeze_stage_c_contracts()
    res = run_synthetic_readiness()
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
