"""Isolated M07D Training Worker: fits frozen estimator/HY03 on authorized profiles only, persists state, and verifies <=1e-5 um reload parity."""

from __future__ import annotations

import argparse
import hashlib
import json
import pickle
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import yaml

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m07d_provenance import verify_matrix_identity
from src.features.m07a_representations import apply_representation


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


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
    ap.add_argument("--variant-id", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--policy", required=True)
    ap.add_argument("--epochs", type=int, required=True)
    ap.add_argument("--fold-id", type=int, required=True)
    ap.add_argument("--train-npz", required=True)
    ap.add_argument("--expected-pop-sha", required=True)
    ap.add_argument("--expected-ids-sha", required=True)
    ap.add_argument("--cfg-yaml", required=True)
    args = ap.parse_args()

    t0 = time.monotonic()
    run_dir = Path(args.run_dir)
    vid, mid, k = args.variant_id, args.model_id, args.fold_id
    cfg = yaml.safe_load(Path(args.cfg_yaml).read_text(encoding="utf-8"))[mid]

    tz = np.load(args.train_npz)
    X_raw = tz["X_expanded"].astype(np.float32)
    y_train = tz["y_expanded"].astype(np.float64)
    ids_exp = tz["source_row_id_expanded"] if "source_row_id_expanded" in tz else np.concatenate([tz["source_row_id_orig"], tz["source_row_id_orig"]])

    # Worker-level matrix identity verification (D-020D)
    pop_sha = verify_matrix_identity(
        X_raw, ids_exp,
        expected_array_sha=args.expected_pop_sha,
        expected_ids=ids_exp,
        expected_dtype="float32",
        label=f"{vid}_fold_{k}_train",
    )
    ids_sha = array_sha256(ids_exp).upper()
    assert ids_sha == args.expected_ids_sha.upper(), "Train IDs SHA mismatch!"

    probe_X = build_synthetic_probe()
    probe_path = run_dir / "reload_probes" / f"{vid}__fold_{k}__probe.csv"
    probe_path.parent.mkdir(parents=True, exist_ok=True)

    if mid == "HY03":
        import torch
        from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact, verify_v11_reload_parity
        from src.evaluation.m07c_hy03_training_v1_1 import train_hy03_v11_fixed_epochs

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for HY03.")
        device = torch.device("cuda:0")
        arch_alias = "HY03-V01" if "SINGLE_RAW" in vid else "HY03-V04"
        model, std, history, train_sum = train_hy03_v11_fixed_epochs(
            X_raw, y_train, arch_alias,
            epochs=args.epochs, batch_size=128, lr=0.001, weight_decay=0.0001, seed=42, device=device,
        )
        pd.DataFrame(history).to_csv(run_dir / "training_history" / f"{vid}__fold_{k}__history.csv", index=False)

        art_path = run_dir / "artifacts" / f"{vid}__fold_{k}.pt"
        art_sha = save_hy03_v11_artifact(
            art_path, model, std,
            {
                "variant_id": arch_alias, "m07d_variant_id": vid, "fold_id": k,
                "epochs_completed": args.epochs, "optimizer_steps": train_sum["total_optimizer_steps"],
                "pop_sha256": pop_sha, "ids_sha256": ids_sha,
            },
        )
        _, _, rel_rep, p_mem, p_rel = verify_v11_reload_parity(model, art_path, arch_alias, std, probe_X, device, batch_size=128)
        pd.DataFrame({"probe_row": np.arange(len(p_mem)), "pred_mem_um": p_mem, "pred_rel_um": p_rel, "abs_diff_um": np.abs(p_mem - p_rel)}).to_csv(probe_path, index=False)
        res = {
            "status": "COMPLETE", "variant_id": vid, "fold_id": k, "epochs_completed": args.epochs,
            "optimizer_steps": train_sum["total_optimizer_steps"], "artifact_path": str(art_path),
            "artifact_sha256": art_sha, "reload_max_diff_um": rel_rep["max_abs_diff_um"],
            "pop_sha256": pop_sha, "ids_sha256": ids_sha, "train_sec": train_sum["train_sec"],
            "total_sec": time.monotonic() - t0, "peak_cuda_alloc_mb": train_sum["peak_cuda_alloc_mb"],
            "peak_cuda_res_mb": train_sum["peak_cuda_res_mb"],
        }
    else:
        # ML01, ML05, DL03 on RP05
        X_feat = apply_representation(X_raw, "RP05")
        X_probe_feat = apply_representation(probe_X, "RP05")
        t_fit0 = time.monotonic()
        if mid == "ML01":
            from sklearn.ensemble import ExtraTreesRegressor
            est = ExtraTreesRegressor(**cfg)
            est.fit(X_feat, y_train)
            epochs_done, steps_done = 0, 0
        elif mid == "ML05":
            import lightgbm as lgb
            est = lgb.LGBMRegressor(**cfg)
            est.fit(X_feat, y_train)
            epochs_done, steps_done = 0, 0
        elif mid == "DL03":
            import torch
            from pytabkit import RealMLP_TD_Regressor
            if not torch.cuda.is_available():
                raise RuntimeError("BLOCKED_CUDA: CUDA required for DL03.")
            est = RealMLP_TD_Regressor(**cfg)
            est.fit(X_feat, y_train)
            epochs_done = int(cfg.get("n_epochs", 140))
            steps_done = epochs_done * (len(X_feat) // 128)
        else:
            raise ValueError(f"Unsupported model_id: {mid}")
        train_sec = time.monotonic() - t_fit0

        p_mem = np.asarray(est.predict(X_probe_feat), dtype=np.float64).reshape(-1)
        art_path = run_dir / "artifacts" / f"{vid}__fold_{k}.pkl"
        art_path.parent.mkdir(parents=True, exist_ok=True)
        with art_path.open("wb") as f:
            pickle.dump({"variant_id": vid, "model_id": mid, "estimator": est, "pop_sha256": pop_sha, "ids_sha256": ids_sha}, f)
        art_sha = sha256_file(art_path)
        with art_path.open("rb") as f:
            reloaded = pickle.load(f)["estimator"]
        p_rel = np.asarray(reloaded.predict(X_probe_feat), dtype=np.float64).reshape(-1)
        max_diff = float(np.max(np.abs(p_mem - p_rel)))
        assert max_diff <= 1e-5, f"Reload parity failed: {max_diff}"
        pd.DataFrame({"probe_row": np.arange(len(p_mem)), "pred_mem_um": p_mem, "pred_rel_um": p_rel, "abs_diff_um": np.abs(p_mem - p_rel)}).to_csv(probe_path, index=False)
        res = {
            "status": "COMPLETE", "variant_id": vid, "fold_id": k, "epochs_completed": epochs_done,
            "optimizer_steps": steps_done, "artifact_path": str(art_path), "artifact_sha256": art_sha,
            "reload_max_diff_um": max_diff, "pop_sha256": pop_sha, "ids_sha256": ids_sha,
            "train_sec": train_sec, "total_sec": time.monotonic() - t0,
        }

    att_dir = run_dir / "execution" / vid / f"fold_{k}" / "attempt_001"
    att_dir.mkdir(parents=True, exist_ok=True)
    (att_dir / "train_worker_result.json").write_text(json.dumps(res, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
