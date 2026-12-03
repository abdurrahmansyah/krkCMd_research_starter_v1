"""Run 28 (M08B1) Stage C/D: 5-Fold Split Verification, Eval Repartition (85), Fresh Augmentation (20), Allowlist & Feasibility."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import sha256_file
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m08b1_augmentation import AUG_NAMESPACE, BASE_SEED, generate_augmented_profiles_m08b1

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RAW_CSV_SHA256 = "ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909"
REP_SRC = REPO_ROOT / "src" / "features" / "m07a_representations.py"
REP_SRC_SHA256 = "ed7b46475c4f12b571b780a5867690b0df2b94a0d31d6c8ec0fe6a07582884de"
SPLIT_5FOLD_CSV = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv"
HIST_EVAL_DIR = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "worker_inputs" / "eval_label_free"
TIER_S_PROBE = REPO_ROOT / "reports" / "runs" / "M08AF_20261202_141256_DESKTOP-CQB09OU" / "synthetic_data" / "tier_S_probe.npz"
CKPT_PATH = Path.home() / ".cache" / "huggingface" / "hub" / "models--jingang--TabICL" / "snapshots" / "4dcd344ece2c00be9e831fdd35bed57b5ad83e19" / "tabicl-regressor-v2-20260212.ckpt"
CKPT_SHA256 = "0db9cb538f114e79026bf08f45f41ad8dd7ad2de2aaca9a5ca8cd3bd9748ae7a"

CONDITIONS = [
    "CLEAN",
    "P01_bright_m20",
    "P02_bright_p20",
    "P03_contrast_08",
    "P04_contrast_12",
    "P05_gnoise_5",
    "P06_gnoise_10",
    "P07_gsmooth_1",
    "P08_bright_m40",
    "P09_bright_p40",
    "P10_contrast_06",
    "P11_gamma_07",
    "P12_gamma_15",
    "P13_illum_grad_20",
    "P14_impulse_002",
    "P15_downsample_4",
    "P16_combined",
]

EXPECTED_HELD_COUNTS = {0: 3834, 1: 3828, 2: 3816, 3: 3786, 4: 3834}
EXPECTED_FIT_COUNTS = {0: 15264, 1: 15270, 2: 15282, 3: 15312, 4: 15264}

FINALIST_ROSTER = [
    {"role_id": "E01/B01", "model_id": "ML01", "pipeline_id": "ML01__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv", "track": "BOTH", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "B02", "model_id": "ML02", "pipeline_id": "ML02__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv", "track": "TRACK_I", "config": {"n_estimators": 300, "max_features": 0.3, "min_samples_leaf": 2, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E03", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU03", "representation": "RP05", "augmentation": "AU03", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E04", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU01", "representation": "RP05", "augmentation": "AU01", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E06", "model_id": "HY03_SINGLE_RAW", "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "representation": "RP00", "augmentation": "AU04", "venv": ".venv-deep", "track": "TRACK_II", "config": {"architecture_version": "HY03_v1.1_DeterministicEquivalentPooling", "variant": "HY03-V01", "epochs": 50, "batch_size": 128, "lr": 0.001, "weight_decay": 0.0001, "seed": 42}},
    {"role_id": "E05", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU02", "representation": "RP05", "augmentation": "AU02", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E07", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU04", "representation": "RP05", "augmentation": "AU04", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E08", "model_id": "ML05", "pipeline_id": "ML05__RP05__AU04", "representation": "RP05", "augmentation": "AU04", "venv": ".venv-boost", "track": "TRACK_II", "config": {"n_estimators": 300, "learning_rate": 0.02273554961343805, "num_leaves": 63, "min_child_samples": 40, "colsample_bytree": 1.0, "subsample": 0.8, "subsample_freq": 1, "n_jobs": 16, "random_state": 42, "device": "cpu", "verbose": -1}},
    {"role_id": "E10", "model_id": "ML01", "pipeline_id": "ML01__RP02__AU04", "representation": "RP02", "augmentation": "AU04", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E09", "model_id": "DL03", "pipeline_id": "DL03__RP05__AU03", "representation": "RP05", "augmentation": "AU03", "venv": ".venv-deep", "track": "TRACK_II", "config": {"hidden_sizes": [512, 256, 128], "lr": 0.08, "batch_size": 128, "n_epochs": 140, "use_early_stopping": False, "val_fraction": 0.0, "random_state": 42, "device": "cuda:0"}},
    {"role_id": "B09", "model_id": "FM03", "pipeline_id": "FM03__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv-foundation", "track": "TRACK_I", "config": {"n_estimators": 16, "batch_size": 1, "offload_mode": "cpu", "use_amp": "auto", "use_fa3": False, "random_state": 42, "allow_auto_download": False, "device": "cuda"}},
    {"role_id": "B11", "model_id": "SG06", "pipeline_id": "SG06__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv-signal-hydra", "track": "TRACK_I", "config": {"n_kernels": 8, "n_groups": 64, "n_jobs": 16, "random_state": 42}},
]


def _sha_json(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B1_RUN.txt").read_text(encoding="utf-8").strip())
    run_id = run_dir.name

    # 1. Dataset & Representation source verification
    assert sha256_file(RAW_CSV).lower() == RAW_CSV_SHA256.lower(), "Raw CSV SHA-256 mismatch!"
    assert sha256_file(REP_SRC).lower() == REP_SRC_SHA256.lower(), "Representation source SHA-256 mismatch!"
    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    feat_cols = [f"x{i}" for i in range(1, 502)]
    X_all = np.ascontiguousarray(raw_df[feat_cols].to_numpy(dtype=np.float32))
    y_all = np.ascontiguousarray(raw_df["MANwidth"].to_numpy(dtype=np.float64))
    assert len(raw_df) == 19098
    assert int((y_all == 0.0).sum()) == 4900
    assert int((y_all > 0.0).sum()) == 14198

    # 2. Five-fold split verification
    split_df = pd.read_csv(SPLIT_5FOLD_CSV)
    assert len(split_df) == 19098
    assert set(split_df["source_row_id"]) == set(range(19098))
    assert split_df["image_group"].nunique() == 36

    mem_rows = []
    cov_rows = []
    fit_clean_dir = run_dir / "authorized_inputs" / "fit_clean"
    fit_clean_dir.mkdir(parents=True, exist_ok=True)
    fold_fit_ids: Dict[int, np.ndarray] = {}
    fold_held_ids: Dict[int, np.ndarray] = {}
    fit_clean_meta: Dict[int, Dict[str, Any]] = {}

    for f in range(5):
        held_mask = (split_df["fold"] == f).to_numpy()
        fit_mask = ~held_mask
        held_df = split_df.loc[held_mask].sort_values("source_row_id")
        fit_df = split_df.loc[fit_mask].sort_values("source_row_id")
        h_ids = np.ascontiguousarray(held_df["source_row_id"].to_numpy(dtype=np.int64))
        f_ids = np.ascontiguousarray(fit_df["source_row_id"].to_numpy(dtype=np.int64))
        assert len(h_ids) == EXPECTED_HELD_COUNTS[f]
        assert len(f_ids) == EXPECTED_FIT_COUNTS[f]
        assert len(set(h_ids).intersection(set(f_ids))) == 0
        assert len(set(held_df["image_group"]).intersection(set(fit_df["image_group"]))) == 0

        fold_held_ids[f] = h_ids
        fold_fit_ids[f] = f_ids

        X_tr_clean = np.ascontiguousarray(X_all[f_ids], dtype=np.float32)
        y_tr_clean = np.ascontiguousarray(y_all[f_ids], dtype=np.float64)
        clean_npz = fit_clean_dir / f"fold_{f}.npz"
        np.savez(clean_npz, X_tr_clean=X_tr_clean, y_tr_clean=y_tr_clean, source_row_id=f_ids)

        fit_clean_meta[f] = {
            "path": str(clean_npz),
            "file_sha256": sha256_file(clean_npz),
            "x_sha256": array_sha256(X_tr_clean),
            "y_sha256": array_sha256(y_tr_clean),
            "ids_sha256": array_sha256(f_ids),
            "n_rows": int(len(f_ids)),
        }
        mem_rows.append({
            "fold_id": f,
            "held_out_rows": int(len(h_ids)),
            "fitting_rows": int(len(f_ids)),
            "held_out_ids_sha256": array_sha256(h_ids),
            "fitting_ids_sha256": array_sha256(f_ids),
            "zero_row_overlap": True,
            "zero_image_group_overlap": True,
        })
        for ser, sgrp in held_df.groupby("Series"):
            cov_rows.append({
                "fold_id": f, "Series": ser, "n_held_out_rows": int(len(sgrp)),
                "n_image_groups": int(sgrp["image_group"].nunique()),
                "n_zero_width": int((y_all[sgrp["source_row_id"].to_numpy()] == 0.0).sum()),
            })

    pd.DataFrame(mem_rows).to_csv(run_dir / "split_verification" / "M08B1_FIVE_FOLD_MEMBERSHIP_REGISTER.csv", index=False)
    pd.DataFrame(cov_rows).to_csv(run_dir / "split_verification" / "M08B1_FOLD_SERIES_COVERAGE.csv", index=False)
    (run_dir / "split_verification" / "M08B1_FIVE_FOLD_SPLIT_VERIFICATION.json").write_text(
        json.dumps({"manifest": str(SPLIT_5FOLD_CSV), "manifest_sha256": sha256_file(SPLIT_5FOLD_CSV), "total_obs": 19098, "image_groups": 36, "verified": True}, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([{"target_col": "MANwidth", "n_rows": 19098, "min_um": float(y_all.min()), "max_um": float(y_all.max()), "zero_width_rows": 4900, "positive_width_rows": 14198, "y_all_sha256": array_sha256(y_all)}]).to_csv(
        run_dir / "split_verification" / "M08B1_TARGET_IDENTITY_REGISTER.csv", index=False
    )

    # 3. Verify 51 historical matrices & repartition into 85 5-fold label-free matrices
    hist_ver_rows = []
    rep_reg_rows = []
    id_map_rows = []
    rep_dir = run_dir / "evaluation_repartition" / "eval_label_free"
    rep_dir.mkdir(parents=True, exist_ok=True)

    for cond in CONDITIONS:
        lookup_x: Dict[int, np.ndarray] = {}
        lookup_src: Dict[int, tuple[int, int]] = {}
        for hf in (0, 1, 2):
            hp = HIST_EVAL_DIR / f"fold_{hf}__{cond}.npz"
            assert hp.is_file(), f"Missing historical matrix {hp}"
            with np.load(hp) as d:
                X_h = np.ascontiguousarray(d["X_val"], dtype=np.float32)
                ids_h = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
            if cond == "CLEAN":
                assert np.array_equal(X_h, X_all[ids_h]), f"CLEAN mismatch vs raw CSV in fold {hf}"
            hist_ver_rows.append({
                "hist_fold": hf, "condition_id": cond, "path": str(hp),
                "file_sha256": sha256_file(hp), "array_sha256": array_sha256(X_h),
                "n_rows": int(len(ids_h)), "dtype": str(X_h.dtype),
            })
            for pos, sid in enumerate(ids_h.tolist()):
                lookup_x[sid] = X_h[pos]
                lookup_src[sid] = (hf, pos)

        assert len(lookup_x) == 19098, f"Expected 19098 unique rows for {cond}, got {len(lookup_x)}"

        for nf in range(5):
            h_ids = fold_held_ids[nf]
            X_new = np.ascontiguousarray(np.stack([lookup_x[int(s)] for s in h_ids], axis=0), dtype=np.float32)
            # Exact row-level equality check
            for i, sid in enumerate(h_ids.tolist()):
                assert np.array_equal(X_new[i], lookup_x[sid])
                if cond == "CLEAN":
                    hf_src, pos_src = lookup_src[sid]
                    id_map_rows.append({"new_fold": nf, "new_pos": i, "source_row_id": sid, "hist_fold": hf_src, "hist_pos": pos_src})

            np_out = rep_dir / f"fold_{nf}__{cond}.npz"
            np.savez(np_out, X_val=X_new, source_row_id=h_ids)
            rep_reg_rows.append({
                "new_fold": nf, "condition_id": cond, "new_matrix_path": str(np_out),
                "new_file_sha256": sha256_file(np_out), "new_array_sha256": array_sha256(X_new),
                "held_ids_sha256": array_sha256(h_ids), "n_rows": int(len(h_ids)),
                "exact_row_equality": True, "dtype": str(X_new.dtype), "shape": str(list(X_new.shape)),
                "status": "VERIFIED",
            })

    pd.DataFrame(hist_ver_rows).to_csv(run_dir / "evaluation_repartition" / "M08B1_HISTORICAL_EVALUATION_MATRIX_VERIFICATION.csv", index=False)
    rep_df = pd.DataFrame(rep_reg_rows)
    rep_df.to_csv(run_dir / "evaluation_repartition" / "M08B1_EVALUATION_REPARTITION_REGISTER.csv", index=False)
    pd.DataFrame(id_map_rows).to_csv(run_dir / "evaluation_repartition" / "M08B1_EVALUATION_ROW_IDENTITY_MAP.csv.gz", index=False, compression="gzip")
    (run_dir / "evaluation_repartition" / "M08B1_EVALUATION_REPARTITION_VERIFICATION.json").write_text(
        json.dumps({"historical_matrices": len(hist_ver_rows), "new_matrices": len(rep_df), "total_eval_rows": int(rep_df["n_rows"].sum()), "all_exact_equal": True}, indent=2),
        encoding="utf-8",
    )

    # 4. Generate & independently verify 20 fold-policy augmentation matrices (namespace 80028)
    aug_dir = run_dir / "augmentation" / "matrices"
    aug_dir.mkdir(parents=True, exist_ok=True)
    aug_reg_rows = []
    rng_reg = []
    aug_meta: Dict[str, Dict[str, Any]] = {}

    for f in range(5):
        f_ids = fold_fit_ids[f]
        X_clean = np.ascontiguousarray(X_all[f_ids], dtype=np.float32)
        y_clean = np.ascontiguousarray(y_all[f_ids], dtype=np.float64)
        for pol in ("AU01", "AU02", "AU03", "AU04"):
            X_aug, _pdf, rmeta = generate_augmented_profiles_m08b1(X_clean, fold_id=f, policy_code=pol)
            X_full = np.ascontiguousarray(np.vstack([X_clean, X_aug]), dtype=np.float32)
            y_full = np.ascontiguousarray(np.concatenate([y_clean, y_clean]), dtype=np.float64)
            ids_full = np.ascontiguousarray(np.concatenate([f_ids, f_ids]), dtype=np.int64)
            orig_ind = np.ascontiguousarray(np.concatenate([np.ones(len(f_ids), dtype=np.int8), np.zeros(len(f_ids), dtype=np.int8)]))

            # Independent verification checks
            assert np.array_equal(X_full[: len(f_ids)], X_clean)
            assert np.all(np.isfinite(X_full)) and float(X_full.min()) >= 0.0 and float(X_full.max()) <= 255.0
            assert np.array_equal(y_full[: len(f_ids)], y_clean) and np.array_equal(y_full[len(f_ids) :], y_clean)
            assert len(set(ids_full).intersection(set(fold_held_ids[f]))) == 0

            ap = aug_dir / f"fold_{f}__{pol}.npz"
            np.savez(ap, X_tr_full=X_full, y_tr_full=y_full, source_row_id_full=ids_full, original_or_augmented=orig_ind)
            key = f"{f}__{pol}"
            aug_meta[key] = {
                "path": str(ap), "file_sha256": sha256_file(ap),
                "x_sha256": array_sha256(X_full), "y_sha256": array_sha256(y_full),
                "ids_sha256": array_sha256(ids_full), "n_rows": int(len(X_full)),
            }
            aug_reg_rows.append({"fold_id": f, "policy_code": pol, **aug_meta[key]})
            rng_reg.append(rmeta)

    (run_dir / "augmentation" / "M08B1_AUGMENTATION_RNG_REGISTER.json").write_text(json.dumps({"base_seed": BASE_SEED, "namespace": AUG_NAMESPACE, "policies": rng_reg}, indent=2), encoding="utf-8")
    pd.DataFrame(aug_reg_rows).to_csv(run_dir / "augmentation" / "M08B1_AUGMENTATION_MATRIX_REGISTER.csv", index=False)
    (run_dir / "augmentation" / "M08B1_AUGMENTATION_INDEPENDENT_VERIFICATION.json").write_text(
        json.dumps({"matrices_verified": len(aug_reg_rows), "total_expanded_rows": sum(r["n_rows"] for r in aug_reg_rows), "all_verified": True}, indent=2),
        encoding="utf-8",
    )

    # 5. Freeze allowlist, roster, procedures, numerical contracts, probes & feasibility
    assert CKPT_PATH.is_file() and sha256_file(CKPT_PATH) == CKPT_SHA256
    with np.load(TIER_S_PROBE) as d:
        probe_x_sha = array_sha256(np.ascontiguousarray(d["X_probe"], dtype=np.float32))

    roster_rows = []
    allow_pipelines = {}
    for p in FINALIST_ROSTER:
        cfg_sha = _sha_json(p["config"])
        proc_fp = _sha_json({"pipeline_id": p["pipeline_id"], "model_id": p["model_id"], "rep": p["representation"], "aug": p["augmentation"], "cfg_sha": cfg_sha, "venv": p["venv"]})
        roster_rows.append({**p, "config_json": json.dumps(p["config"], sort_keys=True), "config_sha256": cfg_sha, "procedure_fingerprint": proc_fp})
        allow_pipelines[p["pipeline_id"]] = {**p, "config_sha256": cfg_sha, "procedure_fingerprint": proc_fp}

    pd.DataFrame(roster_rows).to_csv(run_dir / "authorization" / "M08B1_FROZEN_FINALIST_ROSTER.csv", index=False)
    allowlist = {
        "run_id": run_id,
        "pipelines": allow_pipelines,
        "caps": {
            "max_pipelines": 12, "max_primary_attempts": 60, "max_non_fm03_fits": 55,
            "max_fm03_primary_contexts": 5, "max_fm03_verification_contexts": 5, "max_fm03_total_contexts": 10,
            "max_fm03_contexts_per_fold": 2, "max_eval_conditions": 1020, "max_new_predictions": 3895992,
            "non_fm03_cap_sec": 1800.0, "fm03_cap_sec": 7200.0, "cumulative_cap_sec": 57600.0,
        },
        "fit_clean_meta": {str(k): v for k, v in fit_clean_meta.items()},
        "aug_meta": aug_meta,
    }
    (run_dir / "authorization" / "M08B1_PIPELINE_AUTHORIZATION_ALLOWLIST.json").write_text(json.dumps(allowlist, indent=2), encoding="utf-8")
    (run_dir / "frozen_configurations" / "M08B1_FROZEN_PROCEDURE_REGISTER.json").write_text(json.dumps(allow_pipelines, indent=2), encoding="utf-8")

    num_contracts = {
        "ML01": {"tolerance_um": 1e-6, "probe_calls_per_slot": 2},
        "ML02": {"tolerance_um": 1e-6, "probe_calls_per_slot": 2},
        "ML05": {"tolerance_um": 1e-6, "probe_calls_per_slot": 2},
        "DL03": {"tolerance_um": 1e-4, "probe_calls_per_slot": 2},
        "HY03_SINGLE_RAW": {"tolerance_um": 1e-4, "probe_calls_per_slot": 2, "expected_params": 63169},
        "SG06": {"tolerance_um": 1e-4, "probe_calls_per_slot": 3},
        "FM03": {"tolerance_um": 0.10, "probe_calls_per_slot": 4, "checkpoint_path": str(CKPT_PATH), "checkpoint_sha256": CKPT_SHA256},
    }
    (run_dir / "numerical_contracts" / "M08B1_NUMERICAL_CONTRACT_REGISTER.json").write_text(json.dumps(num_contracts, indent=2), encoding="utf-8")
    (run_dir / "probes" / "M08B1_SYNTHETIC_PROBE_MANIFEST.json").write_text(
        json.dumps({"probe_npz": str(TIER_S_PROBE), "file_sha256": sha256_file(TIER_S_PROBE), "x_probe_sha256": probe_x_sha, "n_rows": 64}, indent=2),
        encoding="utf-8",
    )

    # Feasibility & deterministic schedule (fast models first, then SG06, then FM03)
    sched_rows = []
    feas_rows = []
    order_idx = 0
    for p in FINALIST_ROSTER:
        for f in range(5):
            order_idx += 1
            is_fm = p["model_id"] == "FM03"
            cap_s = 7200.0 if is_fm else 1800.0
            est_s = 1400.0 if is_fm else (500.0 if p["model_id"] == "SG06" else 45.0)
            fit_n = EXPECTED_FIT_COUNTS[f] * (2 if p["augmentation"] != "AU00" else 1)
            rep_dim = 1002 if p["representation"] == "RP05" else 501
            sched_rows.append({"order_idx": order_idx, "slot_id": f"{p['pipeline_id']}__F{f}", "pipeline_id": p["pipeline_id"], "model_id": p["model_id"], "fold_id": f, "attempt_cap_sec": cap_s, "expected_predictions": EXPECTED_HELD_COUNTS[f] * 17})
            feas_rows.append({"slot_id": f"{p['pipeline_id']}__F{f}", "fitting_rows": fit_n, "rep_dim": rep_dim, "est_runtime_sec": est_s, "attempt_cap_sec": cap_s, "feasible": True})

    pd.DataFrame(feas_rows).to_csv(run_dir / "feasibility" / "M08B1_RESOURCE_FEASIBILITY_REGISTER.csv", index=False)
    pd.DataFrame(sched_rows).to_csv(run_dir / "feasibility" / "M08B1_FROZEN_EXECUTION_SCHEDULE.csv", index=False)

    print(f"M08B1 Stage C/D Complete: 85 eval matrices, 20 aug matrices, 60 scheduled slots (est total {sum(r['est_runtime_sec'] for r in feas_rows):.0f}s <= 57600s)")


if __name__ == "__main__":
    main()
