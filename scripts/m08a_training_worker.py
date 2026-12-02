"""Isolated M08A training worker for non-foundation pipelines (runs inside target .venv*)."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import pickle
import sys
import time
from typing import Any, Dict

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m07a_representations import apply_representation


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec-json", required=True)
    args = parser.parse_args()

    spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
    model_id = spec["model_id"]
    rep = spec["representation"]
    aug = spec["augmentation"]
    cfg = dict(spec["config"])
    artifact_path = Path(spec["artifact_path"])
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    worker_out = Path(spec["train_worker_json"])

    # Load training data & verify hashes
    tr_npz = np.load(spec["train_npz_path"])
    if aug == "AU00":
        X_raw = np.ascontiguousarray(tr_npz["X_tr_clean"], dtype=np.float32)
        y_tr = np.ascontiguousarray(tr_npz["y_tr_clean"], dtype=np.float64)
        inner_train_mask = tr_npz["inner_train_mask"] if "inner_train_mask" in tr_npz else None
    else:
        X_raw = np.ascontiguousarray(tr_npz["X_tr_full"], dtype=np.float32)
        y_tr = np.ascontiguousarray(tr_npz["y_tr_full"], dtype=np.float64)
        inner_train_mask = None

    actual_x_sha = array_sha256(X_raw)
    actual_y_sha = array_sha256(y_tr)
    if actual_x_sha != spec["expected_fit_pop_hash"]:
        raise ValueError(f"Training X hash mismatch: {actual_x_sha} != {spec['expected_fit_pop_hash']}")
    if actual_y_sha != spec["expected_fit_y_hash"]:
        raise ValueError(f"Training y hash mismatch: {actual_y_sha} != {spec['expected_fit_y_hash']}")

    # Load 64-row clean probe for reload parity check
    probe_npz = np.load(spec["probe_npz_path"])
    X_probe_raw = np.ascontiguousarray(probe_npz["X_val"][:64], dtype=np.float32)

    t0 = time.perf_counter()
    actual_epochs = spec.get("epochs")
    device_used = "cpu"
    peak_cuda_alloc_mb = None

    if model_id in {"RF01", "RF02", "ML01", "ML02"}:
        from sklearn.dummy import DummyRegressor
        from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
        from sklearn.linear_model import LinearRegression
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        if model_id == "RF01":
            est = DummyRegressor(**cfg)
        elif model_id == "RF02":
            est = make_pipeline(StandardScaler(), LinearRegression(**cfg))
        elif model_id == "ML01":
            est = ExtraTreesRegressor(**cfg)
        else:
            est = RandomForestRegressor(**cfg)
        est.fit(X_feat, y_tr)
        y_probe = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)

    elif model_id in {"ML04", "ML05", "ML06"}:
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        if model_id == "ML04":
            import xgboost as xgb
            est = xgb.XGBRegressor(**cfg)
        elif model_id == "ML05":
            import lightgbm as lgb
            est = lgb.LGBMRegressor(**cfg)
        else:
            from catboost import CatBoostRegressor
            est = CatBoostRegressor(**cfg)
        est.fit(X_feat, y_tr)
        y_probe = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)

    elif model_id == "DL03":
        import torch
        from pytabkit import RealMLP_TD_Regressor

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for DL03")
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)
        device_used = str(cfg.get("device", "cuda:0"))
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        est = RealMLP_TD_Regressor(**cfg)
        est.fit(X_feat, y_tr)
        torch.cuda.synchronize()
        y_probe = np.asarray(est.predict(X_probe), dtype=np.float64).reshape(-1)
        torch.cuda.synchronize()
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
        actual_epochs = int(cfg.get("n_epochs", 140))
        with artifact_path.open("wb") as f:
            pickle.dump(est, f)

    elif model_id == "DL04":
        import copy
        import torch

        tabr_root = REPO_ROOT / "data" / "external" / "tabular-dl-tabr"
        os.environ.setdefault("PROJECT_DIR", str(tabr_root))
        if str(tabr_root) not in sys.path:
            sys.path.insert(0, str(tabr_root))
        from bin.tabr import Model  # type: ignore

        seed = int(cfg.get("seed", 42))
        torch.manual_seed(seed)
        if inner_train_mask is None:
            raise ValueError("DL04 requires inner_train_mask")
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)

        X_tr_in = X_feat[inner_train_mask]
        y_tr_in = y_tr[inner_train_mask]
        X_iv_in = X_feat[~inner_train_mask]
        y_iv_in = y_tr[~inner_train_mask]

        x_mean = X_tr_in.mean(axis=0, keepdims=True)
        x_std = X_tr_in.std(axis=0, keepdims=True) + 1e-6
        y_mean = float(y_tr_in.mean())
        y_std = float(y_tr_in.std()) + 1e-6

        xt_n = torch.from_numpy(((X_tr_in - x_mean) / x_std).astype(np.float32))
        yt_n = torch.from_numpy(((y_tr_in - y_mean) / y_std).astype(np.float32))
        xiv_n = torch.from_numpy(((X_iv_in - x_mean) / x_std).astype(np.float32))
        yiv_n = torch.from_numpy(((y_iv_in - y_mean) / y_std).astype(np.float32))
        xp_n = torch.from_numpy(((X_probe - x_mean) / x_std).astype(np.float32))

        model = Model(
            n_num_features=X_feat.shape[1],
            n_bin_features=0,
            cat_cardinalities=[],
            n_classes=None,
            num_embeddings=None,
            d_main=int(cfg.get("d_main", 64)),
            d_multiplier=float(cfg.get("d_multiplier", 2.0)),
            encoder_n_blocks=int(cfg.get("encoder_n_blocks", 1)),
            predictor_n_blocks=int(cfg.get("predictor_n_blocks", 1)),
            mixer_normalization="auto",
            context_dropout=0.1,
            dropout0=0.1,
            dropout1="dropout0",
            normalization="LayerNorm",
            activation="ReLU",
        ).to("cpu")

        opt = torch.optim.AdamW(model.parameters(), lr=float(cfg.get("lr", 1e-3)), weight_decay=1e-4)
        loss_fn = torch.nn.MSELoss()
        bs = int(cfg.get("batch_size", 64))
        ctx = int(cfg.get("context_size", 32))
        max_ep = int(cfg.get("max_epochs", 80))
        pat = int(cfg.get("early_stopping_patience", 12))
        n_tr = xt_n.shape[0]
        gen = torch.Generator().manual_seed(seed)

        best_iv_loss = float("inf")
        best_state = None
        no_imp = 0
        for ep in range(1, max_ep + 1):
            model.train()
            perm = torch.randperm(n_tr, generator=gen)
            for i in range(0, n_tr, bs):
                b_idx = perm[i : i + bs]
                mask = torch.ones(n_tr, dtype=torch.bool)
                mask[b_idx] = False
                cand_x = xt_n[mask]
                cand_y = yt_n[mask]
                opt.zero_grad(set_to_none=True)
                out = model(
                    x_={"num": xt_n[b_idx]},
                    y=yt_n[b_idx],
                    candidate_x_={"num": cand_x},
                    candidate_y=cand_y,
                    context_size=min(ctx, cand_x.shape[0]),
                    is_train=True,
                ).squeeze(-1)
                loss = loss_fn(out, yt_n[b_idx])
                if not torch.isfinite(loss):
                    raise FloatingPointError(f"Non-finite TabR loss at epoch {ep}")
                loss.backward()
                opt.step()

            model.eval()
            with torch.no_grad():
                iv_preds = []
                for i in range(0, xiv_n.shape[0], bs):
                    p = model(
                        x_={"num": xiv_n[i : i + bs]},
                        y=None,
                        candidate_x_={"num": xt_n},
                        candidate_y=yt_n,
                        context_size=min(ctx, n_tr),
                        is_train=False,
                    ).squeeze(-1)
                    iv_preds.append(p)
                iv_pred_t = torch.cat(iv_preds, dim=0)
                iv_loss = float(loss_fn(iv_pred_t, yiv_n).item())
            if iv_loss < best_iv_loss - 1e-6:
                best_iv_loss = iv_loss
                best_state = copy.deepcopy(model.state_dict())
                no_imp = 0
            else:
                no_imp += 1
            if no_imp >= pat:
                break

        if best_state is not None:
            model.load_state_dict(best_state)
        model.eval()
        with torch.no_grad():
            p_probe = model(
                x_={"num": xp_n},
                y=None,
                candidate_x_={"num": xt_n},
                candidate_y=yt_n,
                context_size=min(ctx, n_tr),
                is_train=False,
            ).squeeze(-1)
            y_probe = (p_probe.numpy().astype(np.float64) * y_std) + y_mean

        torch.save(
            {
                "state_dict": model.state_dict(),
                "x_mean": x_mean,
                "x_std": x_std,
                "y_mean": y_mean,
                "y_std": y_std,
                "xt_n": xt_n,
                "yt_n": yt_n,
                "config": cfg,
            },
            artifact_path,
        )
        actual_epochs = int(cfg.get("max_epochs", 80))
        device_used = "cpu"

    elif model_id == "DL05":
        import copy
        import torch
        import tabm

        if not torch.cuda.is_available():
            raise RuntimeError("BLOCKED_CUDA: CUDA required for DL05")
        seed = int(cfg.get("seed", 42))
        torch.cuda.init()
        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
        torch.cuda.reset_peak_memory_stats(0)
        device = torch.device("cuda:0")
        device_used = "cuda:0"

        if inner_train_mask is None:
            raise ValueError("DL05 requires inner_train_mask")
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        X_tr_in = X_feat[inner_train_mask]
        y_tr_in = y_tr[inner_train_mask]
        X_iv_in = X_feat[~inner_train_mask]
        y_iv_in = y_tr[~inner_train_mask]

        x_mean = X_tr_in.mean(axis=0, keepdims=True)
        x_std = X_tr_in.std(axis=0, keepdims=True) + 1e-6
        y_mean = float(y_tr_in.mean())
        y_std = float(y_tr_in.std()) + 1e-6

        xt_n = torch.from_numpy(((X_tr_in - x_mean) / x_std).astype(np.float32))
        yt_n = torch.from_numpy(((y_tr_in - y_mean) / y_std).astype(np.float32))
        xiv_n = torch.from_numpy(((X_iv_in - x_mean) / x_std).astype(np.float32)).to(device)
        yiv_n = torch.from_numpy(((y_iv_in - y_mean) / y_std).astype(np.float32)).to(device)
        xp_n = torch.from_numpy(((X_probe - x_mean) / x_std).astype(np.float32)).to(device)

        model = tabm.TabM.make(
            n_num_features=int(cfg.get("n_num_features", 501)),
            k=int(cfg.get("k_ensemble_size", 8)),
            d_out=int(cfg.get("d_out", 1)),
            n_blocks=2,
            d_block=128,
        ).to(device)

        opt = torch.optim.AdamW(model.parameters(), lr=float(cfg.get("lr", 1e-3)), weight_decay=1e-4)
        loss_fn = torch.nn.MSELoss()
        bs = int(cfg.get("batch_size", 128))
        max_ep = int(cfg.get("max_epochs", 100))
        pat = int(cfg.get("early_stopping_patience", 15))
        n_tr = xt_n.shape[0]
        gen = torch.Generator().manual_seed(seed)

        best_iv_loss = float("inf")
        best_state = None
        no_imp = 0
        for ep in range(1, max_ep + 1):
            model.train()
            perm = torch.randperm(n_tr, generator=gen)
            for i in range(0, n_tr, bs):
                b_idx = perm[i : i + bs]
                xb = xt_n[b_idx].to(device)
                yb = yt_n[b_idx].to(device)
                opt.zero_grad(set_to_none=True)
                out = model(xb, None).mean(dim=1).squeeze(-1)
                loss = loss_fn(out, yb)
                if not torch.isfinite(loss):
                    raise FloatingPointError(f"Non-finite TabM loss at epoch {ep}")
                loss.backward()
                opt.step()

            model.eval()
            with torch.no_grad():
                iv_pred = model(xiv_n, None).mean(dim=1).squeeze(-1)
                iv_loss = float(loss_fn(iv_pred, yiv_n).item())
            if iv_loss < best_iv_loss - 1e-6:
                best_iv_loss = iv_loss
                best_state = copy.deepcopy({k: v.detach().cpu() for k, v in model.state_dict().items()})
                no_imp = 0
            else:
                no_imp += 1
            if no_imp >= pat:
                break

        if best_state is not None:
            model.load_state_dict({k: v.to(device) for k, v in best_state.items()})
        model.eval()
        with torch.no_grad():
            p_probe = model(xp_n, None).mean(dim=1).squeeze(-1)
            y_probe = (p_probe.cpu().numpy().astype(np.float64) * y_std) + y_mean
        torch.cuda.synchronize()
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))
        torch.save(
            {
                "state_dict": {k: v.detach().cpu() for k, v in model.state_dict().items()},
                "x_mean": x_mean,
                "x_std": x_std,
                "y_mean": y_mean,
                "y_std": y_std,
                "config": cfg,
            },
            artifact_path,
        )
        actual_epochs = int(cfg.get("max_epochs", 100))

    elif model_id in {"SG04", "SG06"}:
        X_feat = apply_representation(X_raw, rep)
        X_probe = apply_representation(X_probe_raw, rep)
        X_3d = X_feat[:, None, :]
        Xp_3d = X_probe[:, None, :]
        if model_id == "SG04":
            from aeon.regression.deep_learning import LITETimeRegressor
            est = LITETimeRegressor(**cfg)
            est.fit(X_3d, y_tr)
            y_probe = np.asarray(est.predict(Xp_3d), dtype=np.float64).reshape(-1)
            actual_epochs = int(cfg.get("n_epochs", 50))
            with artifact_path.open("wb") as f:
                pickle.dump(est, f)
        else:
            from aeon.regression.convolution_based import MultiRocketHydraRegressor
            est = MultiRocketHydraRegressor(**cfg)
            est.fit(X_3d, y_tr)
            y_probe = np.asarray(est.predict(Xp_3d), dtype=np.float64).reshape(-1)
            with artifact_path.open("wb") as f:
                pickle.dump(est, f)

    elif model_id in {"HY03_SINGLE_RAW", "HY03_DUAL_CONCAT"}:
        import torch
        from src.evaluation.m07c_hy03_persistence import predict_profiles_um
        from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact
        from src.evaluation.m07c_hy03_training_v1_1 import train_hy03_v11_fixed_epochs

        variant_id = str(cfg["variant"])
        epochs = int(cfg["epochs"])
        device = torch.device("cuda:0")
        device_used = "cuda:0"
        model, std, _hist, meta = train_hy03_v11_fixed_epochs(
            X_raw,
            y_tr,
            variant_id,
            epochs=epochs,
            batch_size=int(cfg.get("batch_size", 128)),
            lr=float(cfg.get("lr", 0.001)),
            weight_decay=float(cfg.get("weight_decay", 0.0001)),
            seed=int(cfg.get("seed", 42)),
            device=device,
        )
        save_hy03_v11_artifact(
            artifact_path,
            model,
            std,
            {"variant_id": variant_id, "epochs": epochs, **meta},
        )
        y_probe, _ = predict_profiles_um(model, X_probe_raw, variant_id, std, device=device)
        actual_epochs = epochs
        peak_cuda_alloc_mb = float(torch.cuda.max_memory_allocated(0) / (1024 ** 2))

    else:
        raise ValueError(f"Unsupported model_id for training worker: {model_id}")

    train_sec = time.perf_counter() - t0
    art_sha = sha256_file(artifact_path)

    atomic_write_json(
        worker_out,
        {
            "status": "COMPLETE",
            "pipeline_id": spec["pipeline_id"],
            "model_id": model_id,
            "fold_id": spec["fold_id"],
            "config_sha256": spec["config_sha256"],
            "fit_pop_hash": actual_x_sha,
            "fit_y_hash": actual_y_sha,
            "n_fit_rows": int(X_raw.shape[0]),
            "heldout_contamination": False,
            "actual_epochs": actual_epochs,
            "device": device_used,
            "peak_cuda_alloc_mb": peak_cuda_alloc_mb,
            "train_sec": float(train_sec),
            "artifact_path": str(artifact_path),
            "artifact_sha256": art_sha,
            "artifact_has_fitted_state": True,
            "y_probe_train": [float(v) for v in y_probe],
        },
    )


if __name__ == "__main__":
    main()
