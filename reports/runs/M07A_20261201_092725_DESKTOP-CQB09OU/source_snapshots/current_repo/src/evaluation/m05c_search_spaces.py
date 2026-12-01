"""
src/evaluation/m05c_search_spaces.py

Frozen M05 search-space encoding, decoding, baseline representation, and parameter-mapping
verification for M05C Optuna TPE continuation (D-012E).
"""

from __future__ import annotations

from typing import Any, Dict, List


HIDDEN_SIZES_MAP: Dict[str, List[int]] = {
    "uniform_256": [256, 256, 256],
    "tapered_512_256_128": [512, 256, 128],
}
HIDDEN_SIZES_INV: Dict[tuple[int, ...], str] = {tuple(v): k for k, v in HIDDEN_SIZES_MAP.items()}

MAX_DEPTH_MAP: Dict[str, Any] = {
    "none": None,
    "20": 20,
    "35": 35,
}
MAX_DEPTH_INV: Dict[Any, str] = {v: k for k, v in MAX_DEPTH_MAP.items()}


def get_fixed_params(model_id: str) -> Dict[str, Any]:
    if model_id in {"ML01", "ML02"}:
        return {"n_jobs": 16, "random_state": 42}
    if model_id == "ML04":
        return {"tree_method": "hist", "device": "cpu", "n_jobs": 16, "random_state": 42}
    if model_id == "ML05":
        return {"subsample_freq": 1, "device": "cpu", "n_jobs": 16, "random_state": 42, "verbose": -1}
    if model_id == "ML06":
        return {"task_type": "CPU", "thread_count": 16, "random_seed": 42, "verbose": 0, "allow_writing_files": False}
    if model_id == "DL02":
        return {
            "n_cont_features": 501,
            "d_out": 1,
            "attention_n_heads": 4,
            "ffn_d_hidden_multiplier": 1.333,
            "residual_dropout": 0.0,
            "batch_size": 64,
            "max_epochs": 80,
            "early_stopping_patience": 12,
            "standardization": "train_only_zscore",
            "seed": 42,
        }
    if model_id == "DL03":
        return {
            "batch_size": 128,
            "device": "cuda:0",
            "random_state": 42,
            "use_early_stopping": False,
            "val_fraction": 0.0,
        }
    if model_id == "SG06":
        return {"n_jobs": 16, "random_state": 42}
    raise ValueError(f"Unknown TPE model_id: {model_id}")


def encode_baseline_for_optuna(model_id: str, sci_cfg: Dict[str, Any]) -> Dict[str, Any]:
    if model_id == "ML01":
        return {
            "n_estimators": int(sci_cfg["n_estimators"]),
            "max_features": float(sci_cfg.get("max_features", 1.0)),
            "min_samples_leaf": int(sci_cfg.get("min_samples_leaf", 1)),
            "max_depth_key": MAX_DEPTH_INV[sci_cfg.get("max_depth", None)],
        }
    if model_id == "ML02":
        return {
            "n_estimators": int(sci_cfg["n_estimators"]),
            "max_features": float(sci_cfg.get("max_features", 1.0)),
            "min_samples_leaf": int(sci_cfg.get("min_samples_leaf", 1)),
        }
    if model_id == "ML04":
        return {
            "n_estimators": int(sci_cfg["n_estimators"]),
            "max_depth": int(sci_cfg["max_depth"]),
            "learning_rate": float(sci_cfg["learning_rate"]),
            "subsample": float(sci_cfg["subsample"]),
            "colsample_bytree": float(sci_cfg["colsample_bytree"]),
            "reg_lambda": float(sci_cfg.get("reg_lambda", 1.0)),
        }
    if model_id == "ML05":
        return {
            "n_estimators": int(sci_cfg["n_estimators"]),
            "num_leaves": int(sci_cfg["num_leaves"]),
            "learning_rate": float(sci_cfg["learning_rate"]),
            "subsample": float(sci_cfg["subsample"]),
            "colsample_bytree": float(sci_cfg["colsample_bytree"]),
            "min_child_samples": int(sci_cfg.get("min_child_samples", 20)),
        }
    if model_id == "ML06":
        return {
            "iterations": int(sci_cfg["iterations"]),
            "depth": int(sci_cfg["depth"]),
            "learning_rate": float(sci_cfg["learning_rate"]),
            "l2_leaf_reg": float(sci_cfg.get("l2_leaf_reg", 3.0)),
        }
    if model_id == "DL02":
        return {
            "n_blocks": int(sci_cfg["n_blocks"]),
            "d_block": int(sci_cfg["d_block"]),
            "lr": float(sci_cfg["lr"]),
            "attention_dropout": float(sci_cfg["attention_dropout"]),
            "ffn_dropout": float(sci_cfg["ffn_dropout"]),
        }
    if model_id == "DL03":
        hs = tuple(sci_cfg.get("hidden_sizes", [256, 256, 256]))
        return {
            "n_epochs": int(sci_cfg["n_epochs"]),
            "lr": float(sci_cfg.get("lr", 0.04)),
            "hidden_sizes_key": HIDDEN_SIZES_INV[hs],
        }
    if model_id == "SG06":
        return {
            "n_kernels": int(sci_cfg["n_kernels"]),
            "n_groups": int(sci_cfg["n_groups"]),
        }
    raise ValueError(f"Unknown TPE model_id: {model_id}")


def decode_optuna_params(model_id: str, opt_params: Dict[str, Any]) -> Dict[str, Any]:
    cfg = dict(get_fixed_params(model_id))
    if model_id == "ML01":
        cfg["n_estimators"] = int(opt_params["n_estimators"])
        cfg["max_features"] = float(opt_params["max_features"])
        cfg["min_samples_leaf"] = int(opt_params["min_samples_leaf"])
        cfg["max_depth"] = MAX_DEPTH_MAP[str(opt_params["max_depth_key"])]
    elif model_id == "ML02":
        cfg["n_estimators"] = int(opt_params["n_estimators"])
        cfg["max_features"] = float(opt_params["max_features"])
        cfg["min_samples_leaf"] = int(opt_params["min_samples_leaf"])
    elif model_id == "ML04":
        cfg["n_estimators"] = int(opt_params["n_estimators"])
        cfg["max_depth"] = int(opt_params["max_depth"])
        cfg["learning_rate"] = float(opt_params["learning_rate"])
        cfg["subsample"] = float(opt_params["subsample"])
        cfg["colsample_bytree"] = float(opt_params["colsample_bytree"])
        cfg["reg_lambda"] = float(opt_params["reg_lambda"])
    elif model_id == "ML05":
        cfg["n_estimators"] = int(opt_params["n_estimators"])
        cfg["num_leaves"] = int(opt_params["num_leaves"])
        cfg["learning_rate"] = float(opt_params["learning_rate"])
        cfg["subsample"] = float(opt_params["subsample"])
        cfg["colsample_bytree"] = float(opt_params["colsample_bytree"])
        cfg["min_child_samples"] = int(opt_params["min_child_samples"])
    elif model_id == "ML06":
        cfg["iterations"] = int(opt_params["iterations"])
        cfg["depth"] = int(opt_params["depth"])
        cfg["learning_rate"] = float(opt_params["learning_rate"])
        cfg["l2_leaf_reg"] = float(opt_params["l2_leaf_reg"])
    elif model_id == "DL02":
        cfg["n_blocks"] = int(opt_params["n_blocks"])
        cfg["d_block"] = int(opt_params["d_block"])
        if cfg["d_block"] % cfg["attention_n_heads"] != 0:
            raise ValueError("FT-Transformer d_block must be divisible by attention_n_heads=4")
        cfg["lr"] = float(opt_params["lr"])
        cfg["attention_dropout"] = float(opt_params["attention_dropout"])
        cfg["ffn_dropout"] = float(opt_params["ffn_dropout"])
    elif model_id == "DL03":
        cfg["n_epochs"] = int(opt_params["n_epochs"])
        cfg["lr"] = float(opt_params["lr"])
        cfg["hidden_sizes"] = list(HIDDEN_SIZES_MAP[str(opt_params["hidden_sizes_key"])])
    elif model_id == "SG06":
        cfg["n_kernels"] = int(opt_params["n_kernels"])
        cfg["n_groups"] = int(opt_params["n_groups"])
    return cfg


def get_optuna_distributions(model_id: str) -> Dict[str, Any]:
    import optuna.distributions as D

    if model_id == "ML01":
        return {
            "n_estimators": D.CategoricalDistribution([200, 300, 500]),
            "max_features": D.CategoricalDistribution([0.3, 0.5, 0.7, 1.0]),
            "min_samples_leaf": D.IntDistribution(1, 8),
            "max_depth_key": D.CategoricalDistribution(["none", "20", "35"]),
        }
    if model_id == "ML02":
        return {
            "n_estimators": D.CategoricalDistribution([200, 300, 500]),
            "max_features": D.CategoricalDistribution([0.3, 0.5, 0.7, 1.0]),
            "min_samples_leaf": D.IntDistribution(1, 8),
        }
    if model_id == "ML04":
        return {
            "n_estimators": D.CategoricalDistribution([300, 500, 800]),
            "max_depth": D.IntDistribution(4, 10),
            "learning_rate": D.FloatDistribution(0.02, 0.15, log=True),
            "subsample": D.CategoricalDistribution([0.7, 0.8, 0.9, 1.0]),
            "colsample_bytree": D.CategoricalDistribution([0.5, 0.75, 0.8, 1.0]),
            "reg_lambda": D.FloatDistribution(0.5, 10.0, log=True),
        }
    if model_id == "ML05":
        return {
            "n_estimators": D.CategoricalDistribution([300, 500, 800]),
            "num_leaves": D.CategoricalDistribution([31, 63, 127]),
            "learning_rate": D.FloatDistribution(0.02, 0.15, log=True),
            "subsample": D.CategoricalDistribution([0.7, 0.8, 0.9, 1.0]),
            "colsample_bytree": D.CategoricalDistribution([0.5, 0.75, 0.8, 1.0]),
            "min_child_samples": D.CategoricalDistribution([10, 20, 40]),
        }
    if model_id == "ML06":
        return {
            "iterations": D.CategoricalDistribution([600, 1000, 1500]),
            "depth": D.CategoricalDistribution([5, 6, 8]),
            "learning_rate": D.FloatDistribution(0.02, 0.12, log=True),
            "l2_leaf_reg": D.CategoricalDistribution([1.0, 3.0, 9.0]),
        }
    if model_id == "DL02":
        return {
            "n_blocks": D.CategoricalDistribution([2, 3, 4]),
            "d_block": D.CategoricalDistribution([64, 96, 128]),
            "lr": D.FloatDistribution(0.0001, 0.001, log=True),
            "attention_dropout": D.CategoricalDistribution([0.1, 0.2]),
            "ffn_dropout": D.CategoricalDistribution([0.1, 0.2]),
        }
    if model_id == "DL03":
        return {
            "n_epochs": D.CategoricalDistribution([80, 100, 140]),
            "lr": D.CategoricalDistribution([0.02, 0.04, 0.08]),
            "hidden_sizes_key": D.CategoricalDistribution(["uniform_256", "tapered_512_256_128"]),
        }
    if model_id == "SG06":
        return {
            "n_kernels": D.CategoricalDistribution([4, 8]),
            "n_groups": D.CategoricalDistribution([32, 64]),
        }
    raise ValueError(f"Unknown TPE model_id: {model_id}")
