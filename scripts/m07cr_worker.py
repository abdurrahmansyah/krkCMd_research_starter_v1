"""Isolated scientific worker for M07C-R (HY03 v1.1 fitting, reload parity, and 17-condition eval)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import torch

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m07c_hy03_persistence import predict_profiles_um, sha256_file
from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact, verify_v11_reload_parity
from src.evaluation.m07c_hy03_training_v1_1 import train_hy03_v11_fixed_epochs
from src.models.hy03_multiscale_cnn import HY03_VARIANT_SPECS
from src.models.hy03_multiscale_cnn_v1_1 import ARCHITECTURE_VERSION, full_state_sha256

CONDITIONS = [
    "CLEAN",
    "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40",
    "P09_bright_p40", "P10_contrast_06", "P11_gamma_07", "P12_gamma_15",
    "P13_illum_grad_20", "P14_impulse_002", "P15_downsample_4", "P16_combined",
]


def build_synthetic_probe(n: int = 32, seed: int = 1001) -> np.ndarray:
    rng = np.random.default_rng(seed)
    x_grid = np.linspace(0, 1, 501, dtype=np.float32)
    X = np.zeros((n, 501), dtype=np.float32)
    for i in range(n):
        X[i] = np.clip(200.0 - 100.0 * np.exp(-((x_grid - 0.5) / 0.06) ** 2) + rng.normal(0, 3, 501), 0, 255)
    return X


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--m07a-dir", required=True)
    ap.add_argument("--variant-id", required=True)
    ap.add_argument("--fold-id", type=int, required=True)
    ap.add_argument("--attempt-id", required=True)
    ap.add_argument("--train-npz", required=True)
    ap.add_argument("--eval-targets-npz", required=True)
    args = ap.parse_args()

    t_start = time.monotonic()
    run_dir = Path(args.run_dir)
    m07a_dir = Path(args.m07a_dir)
    vid = args.variant_id
    k = args.fold_id
    att_id = args.attempt_id

    if not torch.cuda.is_available():
        raise RuntimeError("BLOCKED_CUDA: CUDA unavailable in worker.")
    device = torch.device("cuda:0")

    # 1. Load isolated fitting data only (never reads krkCMd_table.csv)
    tz = np.load(args.train_npz)
    if "X_expanded" in tz:
        X_train = tz["X_expanded"].astype(np.float32)
        y_train = tz["y_expanded"].astype(np.float64)
        n_orig = int(tz["n_original"])
        n_exp = len(X_train)
    else:
        X_train = tz["X_train"].astype(np.float32)
        y_train = tz["y_train"].astype(np.float64)
        n_orig = len(X_train)
        n_exp = n_orig

    # 2. Fixed 100-epoch CUDA training
    model, std, history, train_sum = train_hy03_v11_fixed_epochs(
        X_train, y_train, vid,
        epochs=100, batch_size=128, lr=0.001, weight_decay=0.0001, seed=42, device=device,
    )

    hist_path = run_dir / "training_history" / f"{vid}__fold_{k}__history.csv"
    pd.DataFrame(history).to_csv(hist_path, index=False)

    # 3. Persist fitted state
    art_path = run_dir / "artifacts" / f"{vid}__fold_{k}.pt"
    t_save0 = time.monotonic()
    art_sha = save_hy03_v11_artifact(
        art_path, model, std,
        {
            "run_id": run_dir.name,
            "variant_id": vid,
            "fold_id": k,
            "attempt_id": att_id,
            "architecture_version": ARCHITECTURE_VERSION,
            "n_orig_rows": n_orig,
            "n_exp_rows": n_exp,
            "init_trainable_sha256": train_sum["init_trainable_sha256"],
            "final_trainable_sha256": train_sum["final_trainable_sha256"],
            "final_full_sha256": train_sum["final_full_sha256"],
            "epochs_completed": 100,
            "optimizer_steps": train_sum["total_optimizer_steps"],
        },
    )
    save_sec = time.monotonic() - t_save0

    # 4. Reload parity gate (<= 1e-5 um)
    probe_X = build_synthetic_probe()
    t_rel0 = time.monotonic()
    rel_model, rel_std, rel_rep, p_mem, p_rel = verify_v11_reload_parity(
        model, art_path, vid, std, probe_X, device, batch_size=128
    )
    rel_sec = time.monotonic() - t_rel0
    probe_path = run_dir / "reload_probes" / f"{vid}__fold_{k}__probe.csv"
    pd.DataFrame({
        "probe_row": np.arange(len(p_mem)),
        "pred_mem_um": p_mem,
        "pred_rel_um": p_rel,
        "abs_diff_um": np.abs(p_mem - p_rel),
    }).to_csv(probe_path, index=False)

    # 5. Load held-out evaluation targets (used strictly after fitting & reload for prediction export)
    et_npz = np.load(args.eval_targets_npz)
    eval_ids_expected = et_npz["source_row_id"]
    eval_y_expected = et_npz["y_true_um"]
    id_to_y = dict(zip(eval_ids_expected.tolist(), eval_y_expected.tolist()))

    # 6. Inference on 17 canonical M07A conditions using RELOADED model
    state_before_inf = full_state_sha256(rel_model)
    clean_ids_ref = np.load(m07a_dir / "authorized_data" / f"fold_{k}_CLEAN.npz")["source_row_id"]
    assert np.array_equal(clean_ids_ref, eval_ids_expected), "CLEAN IDs mismatch expected held-out manifest!"

    spec = HY03_VARIANT_SPECS[vid]
    pred_dfs = []
    gate_summaries = []
    t_inf0 = time.monotonic()
    for cid in CONDITIONS:
        c_npz = np.load(m07a_dir / "authorized_data" / f"fold_{k}_{cid}.npz")
        X_eval = c_npz["X"].astype(np.float32)
        ev_ids = c_npz["source_row_id"]
        # Mandatory row-order assertion at inference boundary (D-018H)
        assert np.array_equal(ev_ids, clean_ids_ref), f"Row-order mismatch on fold={k}, cond={cid}"

        y_raw, g_sum = predict_profiles_um(
            rel_model, X_eval, vid, rel_std, device, batch_size=128, collect_gate=(vid == "HY03-V06")
        )
        y_nonneg = np.maximum(y_raw, 0.0)
        y_true = np.array([id_to_y[int(i)] for i in ev_ids.tolist()], dtype=np.float64)
        pred_dfs.append(pd.DataFrame({
            "model_id": "HY03",
            "variant_id": vid,
            "architecture_id": spec["architecture_id"],
            "architecture_version": ARCHITECTURE_VERSION,
            "augmentation_id": spec["augmentation_code"],
            "fold_id": k,
            "condition_id": cid,
            "source_row_id": ev_ids,
            "y_true_um": y_true,
            "y_pred_raw_um": y_raw,
            "y_pred_nonnegative_um": y_nonneg,
        }))
        if g_sum is not None:
            gate_summaries.append({"variant_id": vid, "fold_id": k, "condition_id": cid, **g_sum})
    torch.cuda.synchronize(device)
    inf_sec = time.monotonic() - t_inf0
    state_after_inf = full_state_sha256(rel_model)
    assert state_before_inf == state_after_inf, "Model state mutated during inference!"

    pred_out = pd.concat(pred_dfs, ignore_index=True)
    pred_path = run_dir / "predictions" / f"{vid}__fold_{k}.csv.gz"
    pred_out.to_csv(pred_path, index=False, compression="gzip")

    if gate_summaries:
        pd.DataFrame(gate_summaries).to_csv(
            run_dir / "execution" / f"{vid}__fold_{k}__gate_summary.csv", index=False
        )

    att_dir = run_dir / "execution" / vid / f"fold_{k}" / att_id
    att_dir.mkdir(parents=True, exist_ok=True)
    res_payload = {
        "status": "COMPLETE",
        "run_id": run_dir.name,
        "variant_id": vid,
        "fold_id": k,
        "attempt_id": att_id,
        "architecture_version": ARCHITECTURE_VERSION,
        "device": str(device),
        "n_orig_rows": n_orig,
        "n_exp_rows": n_exp,
        "epochs_completed": 100,
        "optimizer_steps": train_sum["total_optimizer_steps"],
        "train_sec": train_sum["train_sec"],
        "save_sec": save_sec,
        "reload_sec": rel_sec,
        "inf_sec": inf_sec,
        "total_sec": time.monotonic() - t_start,
        "peak_cuda_alloc_mb": train_sum["peak_cuda_alloc_mb"],
        "peak_cuda_res_mb": train_sum["peak_cuda_res_mb"],
        "artifact_path": str(art_path),
        "artifact_sha256": art_sha,
        "full_state_sha256": train_sum["final_full_sha256"],
        "reload_max_abs_diff_um": rel_rep["max_abs_diff_um"],
        "reload_status": rel_rep["reload_status"],
        "conditions_completed": len(CONDITIONS),
        "prediction_rows": len(pred_out),
        "pred_path": str(pred_path),
        "pred_sha256": sha256_file(pred_path),
    }
    (att_dir / "worker_result.json").write_text(json.dumps(res_payload, indent=2), encoding="utf-8")
    print(json.dumps({"variant_id": vid, "fold_id": k, "status": "COMPLETE", "rows": len(pred_out), "total_sec": round(res_payload["total_sec"], 2)}))


if __name__ == "__main__":
    main()

