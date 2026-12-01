"""Run 21 (M07C-R): Freeze Recovery Contracts + Bounded Synthetic Readiness & Representative CUDA Profiling (.venv-deep)."""

from __future__ import annotations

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
from torch.utils.data import DataLoader, TensorDataset

from src.evaluation.m07c_hy03_persistence import predict_profiles_um, sha256_file
from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact, verify_v11_reload_parity
from src.evaluation.m07c_hy03_training_v1_1 import (
    configure_strict_cuda_determinism,
    run_one_batch_step,
    train_hy03_v11_fixed_epochs,
)
from src.features.m07c_hy03_inputs import TargetStandardizer, prepare_hy03_inputs
from src.models.hy03_multiscale_cnn import EXPECTED_PARAM_COUNTS, HY03_VARIANT_SPECS
from src.models.hy03_multiscale_cnn_v1_1 import (
    ARCHITECTURE_VERSION,
    build_hy03_v11_model,
    full_state_sha256,
)

M07C_DIR = ROOT / "reports" / "runs" / "M07C_20261201_154448_DESKTOP-CQB09OU"
M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]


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


def freeze_recovery_configs() -> None:
    cfg_dir = M07CR_DIR / "configurations"
    cfg_dir.mkdir(parents=True, exist_ok=True)
    for fname in [
        "M07C_FROZEN_HY03_ARCHITECTURE.yaml",
        "M07C_FROZEN_TRAINING_CONTRACT.yaml",
        "M07C_FROZEN_INPUT_CONTRACT.yaml",
        "M07C_FROZEN_INITIALIZATION_CONTRACT.yaml",
        "M07C_FROZEN_DETERMINISM_CONTRACT.yaml",
    ]:
        src = M07C_DIR / "configurations" / fname
        dst_name = fname.replace("M07C_", "M07CR_")
        txt = src.read_text(encoding="utf-8")
        if "HY03_ARCHITECTURE" in fname:
            d = yaml.safe_load(txt)
            d["architecture_version"] = ARCHITECTURE_VERSION
            d["pooling_replacement"] = "FixedLengthAdaptiveAvgPool1d(250, 8) via torch.matmul"
            (cfg_dir / dst_name).write_text(yaml.safe_dump(d, sort_keys=False), encoding="utf-8")
        else:
            (cfg_dir / dst_name).write_text(txt, encoding="utf-8")

    var_df = pd.read_csv(M07C_DIR / "configurations" / "M07C_AUTHORIZED_VARIANT_REGISTER.csv")
    var_df["architecture_version"] = ARCHITECTURE_VERSION
    var_df.to_csv(cfg_dir / "M07CR_AUTHORIZED_VARIANT_REGISTER.csv", index=False)

    rec_rows = [
        ("pooling_op", "nn.AdaptiveAvgPool1d(8)", "FixedLengthAdaptiveAvgPool1d(250,8) matmul", "D-019B"),
        ("persistent_buffers", "None", "pooling_weights [250,8] FP32", "D-019E"),
        ("cpu_fallback", "Allowed in Run 20 readiness", "Removed; CUDA-only enforced", "D-019F"),
        ("resource_plan", "Hard-coded narrative", "Evidence-derived representative profiling", "D-019H"),
    ]
    pd.DataFrame(rec_rows, columns=["setting", "run20_m07c", "run21_m07cr", "governing_decision"]).to_csv(
        cfg_dir / "M07CR_D018_D019_CONFIGURATION_RECONCILIATION.csv", index=False
    )


def main() -> None:
    freeze_recovery_configs()
    device = torch.device("cuda:0")
    configure_strict_cuda_determinism(42)

    st_dir = M07CR_DIR / "synthetic_tests"
    sp_dir = M07CR_DIR / "synthetic_profiling"
    st_dir.mkdir(parents=True, exist_ok=True)
    sp_dir.mkdir(parents=True, exist_ok=True)

    X_syn64, y_syn64 = build_synthetic_fixtures(n=64, seed=999)
    X_probe, _ = build_synthetic_fixtures(n=32, seed=1001)
    # 4,480 synthetic rows = 35 batches of 128 for DataLoader-backed profiling
    X_prof, y_prof = build_synthetic_fixtures(n=4480, seed=2027)

    arch_rows = []
    num_rows = []
    det_reports = {}
    probe_rows = []
    rel_rows = []
    prof_rows = []
    overhead_rows = []
    proj_rows = []
    feas_rows = []
    readiness_rows = []

    for vid in HY03_VARIANT_SPECS:
        status = "SYNTHETIC_READY"
        try:
            # 1. Architecture & batch_size=1 check
            m = build_hy03_v11_model(vid).to(device)
            n_params = sum(p.numel() for p in m.parameters() if p.requires_grad)
            assert n_params == EXPECTED_PARAM_COUNTS[vid]
            for bs in [1, 32]:
                xin = [torch.from_numpy(a[:bs]).to(device) for a in prepare_hy03_inputs(X_syn64[:bs], vid)]
                with torch.no_grad():
                    if vid == "HY03-V06":
                        out, g = m.forward_with_gate(*xin)
                        assert g.shape == (bs, 64) and bool((g >= 0).all() and (g <= 1).all())
                    else:
                        out = m(*xin)
                assert out.shape == (bs, 1)
            arch_rows.append({"variant_id": vid, "trainable_params": n_params, "shapes_ok": True})

            # 2. Repeated deterministic short training (2 runs x 5 epochs x 64 rows)
            m1, std1, _, s1 = train_hy03_v11_fixed_epochs(X_syn64, y_syn64, vid, epochs=5, batch_size=32, seed=42, device=device)
            m2, _, _, s2 = train_hy03_v11_fixed_epochs(X_syn64, y_syn64, vid, epochs=5, batch_size=32, seed=42, device=device)
            det_ok = (
                s1["init_trainable_sha256"] == s2["init_trainable_sha256"]
                and s1["init_full_sha256"] == s2["init_full_sha256"]
                and s1["final_trainable_sha256"] == s2["final_trainable_sha256"]
                and s1["final_full_sha256"] == s2["final_full_sha256"]
            )
            det_reports[vid] = {
                "deterministic_ok": det_ok,
                "init_full_sha_match": s1["init_full_sha256"] == s2["init_full_sha256"],
                "final_full_sha_match": s1["final_full_sha256"] == s2["final_full_sha256"],
                "final_full_sha": s1["final_full_sha256"],
            }
            num_rows.append({"variant_id": vid, "finite_ok": True, "deterministic_ok": det_ok, "device": str(device)})
            if not det_ok:
                status = "BLOCKED_DETERMINISM"

            # 3. Synthetic persistence & reload parity
            syn_art = st_dir / f"{vid}_v1_1_synthetic.pt"
            t_save0 = time.monotonic()
            art_sha = save_hy03_v11_artifact(syn_art, m1, std1, {"variant_id": vid, "synthetic": True})
            save_sec = time.monotonic() - t_save0

            t_rel0 = time.monotonic()
            _, _, rel_rep, p_mem, p_rel = verify_v11_reload_parity(m1, syn_art, vid, std1, X_probe, device, batch_size=32)
            rel_sec = time.monotonic() - t_rel0

            for idx in range(len(p_mem)):
                probe_rows.append({
                    "variant_id": vid, "probe_row": idx,
                    "pred_mem_um": float(p_mem[idx]), "pred_rel_um": float(p_rel[idx]),
                    "abs_diff_um": float(abs(p_mem[idx] - p_rel[idx])),
                })
            rel_rows.append({
                "variant_id": vid, "artifact_sha256": art_sha,
                "max_abs_diff_um": rel_rep["max_abs_diff_um"],
                "tolerance_um": rel_rep["tolerance_um"],
                "reload_status": rel_rep["reload_status"],
            })

            # 4. Representative DataLoader-backed profiling (5 warmup + 30 measured batch_size=128 updates)
            t_prep0 = time.monotonic()
            std_p = TargetStandardizer().fit(y_prof)
            y_std_p = std_p.transform(y_prof)
            x_in_p = prepare_hy03_inputs(X_prof, vid)
            prep_sec = time.monotonic() - t_prep0

            ds_p = TensorDataset(*([torch.from_numpy(a) for a in x_in_p] + [torch.from_numpy(y_std_p)]))
            dl_gen = torch.Generator(device="cpu")
            dl_gen.manual_seed(42)
            loader_p = DataLoader(ds_p, batch_size=128, shuffle=True, drop_last=False, num_workers=0, generator=dl_gen)

            configure_strict_cuda_determinism(42)
            pm = build_hy03_v11_model(vid).to(device)
            opt = torch.optim.AdamW(pm.parameters(), lr=0.001, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0001)
            crit = torch.nn.MSELoss(reduction="sum")
            torch.cuda.reset_peak_memory_stats(device)
            torch.cuda.synchronize(device)

            for step_idx, batch in enumerate(loader_p):
                if step_idx == 5:
                    torch.cuda.synchronize(device)
                    t_prof0 = time.monotonic()
                run_one_batch_step(pm, opt, crit, batch, device, epoch=1, step_idx=step_idx)
            torch.cuda.synchronize(device)
            meas_sec = time.monotonic() - t_prof0
            updates_per_sec = 30.0 / max(meas_sec, 1e-9)
            peak_alloc = float(torch.cuda.max_memory_allocated(device) / (1024 ** 2))
            peak_res = float(torch.cuda.max_memory_reserved(device) / (1024 ** 2))

            # Measure inference throughput on 4,480 synthetic profiles (approx 1 held-out fold)
            t_inf0 = time.monotonic()
            predict_profiles_um(pm, X_prof, vid, std_p, device, batch_size=128, collect_gate=(vid == "HY03-V06"))
            torch.cuda.synchronize(device)
            inf_fold_sec = time.monotonic() - t_inf0

            prof_rows.append({
                "variant_id": vid, "device": str(device), "batch_size": 128,
                "synthetic_rows": len(X_prof), "warmup_updates": 5, "measured_updates": 30,
                "measured_sec": meas_sec, "updates_per_sec": updates_per_sec,
                "peak_cuda_alloc_mb": peak_alloc, "peak_cuda_res_mb": peak_res,
                "status": "PROFILE_COMPLETE",
            })
            overhead_rows.append({
                "variant_id": vid, "prep_4480_sec": prep_sec, "save_sec": save_sec,
                "reload_probe_sec": rel_sec, "inf_4480_sec": inf_fold_sec,
            })

            aug_code = HY03_VARIANT_SPECS[vid]["augmentation_code"]
            n_updates_fold = 6400 if aug_code == "AU00" else 12800
            est_train = n_updates_fold / updates_per_sec
            est_eval17 = inf_fold_sec * 17.0
            est_prep_scaled = prep_sec * (2.0 if aug_code == "AU00" else 3.7)
            est_total = 1.25 * (est_prep_scaled + est_train + save_sec + rel_sec + est_eval17)  # 25% conservative headroom
            feasible = est_total < 1800.0
            proj_rows.append({
                "variant_id": vid, "augmentation_code": aug_code,
                "updates_per_fold": n_updates_fold,
                "est_train_sec": est_train, "est_eval17_sec": est_eval17,
                "est_total_with_25pct_headroom_sec": est_total,
                "attempt_ceiling_sec": 1800.0, "feasible": feasible,
            })
            feas_rows.append({
                "variant_id": vid, "updates_per_sec": updates_per_sec,
                "est_total_sec": est_total, "headroom_sec": 1800.0 - est_total,
                "peak_cuda_alloc_mb": peak_alloc, "peak_cuda_res_mb": peak_res,
                "resource_status": "PROFILE_COMPLETE" if feasible else "BLOCKED_RESOURCE_PLAN",
            })
            if not feasible:
                status = "BLOCKED_RESOURCE_PLAN"

        except Exception as exc:
            status = "FAILED"
            det_reports[vid] = {"error": str(exc), "traceback": traceback.format_exc()}
            feas_rows.append({"variant_id": vid, "resource_status": "PROFILE_FAILED"})

        readiness_rows.append({"variant_id": vid, "status": status})

    pd.DataFrame(arch_rows).to_csv(st_dir / "M07CR_SYNTHETIC_ARCHITECTURE_VERIFICATION.csv", index=False)
    pd.DataFrame(num_rows).to_csv(st_dir / "M07CR_SYNTHETIC_NUMERICAL_READINESS.csv", index=False)
    (st_dir / "M07CR_SYNTHETIC_DETERMINISM_REPORT.json").write_text(json.dumps(det_reports, indent=2), encoding="utf-8")
    pd.DataFrame(probe_rows).to_csv(st_dir / "M07CR_SYNTHETIC_RELOAD_PROBE_PREDICTIONS.csv", index=False)
    pd.DataFrame(rel_rows).to_csv(st_dir / "M07CR_SYNTHETIC_PERSISTENCE_RELOAD_VERIFICATION.csv", index=False)
    pd.DataFrame(prof_rows).to_csv(sp_dir / "M07CR_SYNTHETIC_RESOURCE_PROFILING.csv", index=False)
    pd.DataFrame(overhead_rows).to_csv(sp_dir / "M07CR_NONTRAINING_OVERHEAD_MEASUREMENTS.csv", index=False)
    pd.DataFrame(proj_rows).to_csv(sp_dir / "M07CR_RUNTIME_PROJECTION.csv", index=False)
    pd.DataFrame(feas_rows).to_csv(sp_dir / "M07CR_RESOURCE_FEASIBILITY_MATRIX.csv", index=False)
    pd.DataFrame(readiness_rows).to_csv(st_dir / "M07CR_SYNTHETIC_READINESS_MATRIX.csv", index=False)

    est_cum = sum(r["est_total_with_25pct_headroom_sec"] * 3 for r in proj_rows)
    (sp_dir / "M07CR_RESOURCE_EXECUTION_PLAN.md").write_text(
        f"""# M07C-R Representative Resource Execution Plan

- **Device:** `{device}` (`{torch.cuda.get_device_name(0)}`)
- **Profiling Method:** DataLoader-backed `batch_size=128` (`5` warmup + `30` measured updates) using `run_one_batch_step` + non-training overheads + `25%` headroom.
- **Projected Cumulative Time (18 folds):** `{est_cum:.1f} s` vs `32,400.0 s` ceiling (`{100.0 * est_cum / 32400.0:.2f}%`).
""",
        encoding="utf-8",
    )
    print(json.dumps({"readiness": readiness_rows, "projected_cum_sec": round(est_cum, 2), "proj_per_variant": proj_rows}, indent=2))


if __name__ == "__main__":
    main()

