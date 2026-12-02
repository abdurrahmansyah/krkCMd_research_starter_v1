"""Run 23 (M08A) Data Preparation: Protocol B Fold Matrices, AU04 (namespace=80023), and 51 Canonical Eval Matrices."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import scipy
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m04a_data import FEATURE_COLS, TARGET_COL
from src.evaluation.m06_data_and_perturbations import FAMILY_MAP, FN_MAP, array_sha256
from src.features.m08a_augmentation import BASE_SEED, M08A_AUG_NAMESPACE, generate_m08a_augmented_profiles

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
PROTOCOL_B_MANIFEST = (
    REPO_ROOT
    / "reports"
    / "runs"
    / "M03_20261126_132016_DESKTOP-CQB09OU"
    / "M03_PROPOSED_SPLIT_MANIFESTS"
    / "protocol_b_series_image_3fold.csv"
)
M03_PERT_REG = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PERTURBATION_REGISTER.yaml"


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    folds_dir = run_dir / "data_prep" / "folds"
    eval_dir = run_dir / "data_prep" / "eval_matrices"
    folds_dir.mkdir(parents=True, exist_ok=True)
    eval_dir.mkdir(parents=True, exist_ok=True)

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    pb_df = pd.read_csv(PROTOCOL_B_MANIFEST)
    merged = raw_df.merge(pb_df[["source_row_id", "image_group", "fold"]], on="source_row_id", how="inner")
    assert len(merged) == 19098

    pert_reg = yaml.safe_load(M03_PERT_REG.read_text(encoding="utf-8"))
    all_conds = list(pert_reg["m00_legacy_perturbations"]) + list(pert_reg["expanded_perturbations"])
    assert len(all_conds) == 16

    aug_records = []
    eval_records = []

    for fold_id in [0, 1, 2]:
        tr_df = merged.loc[merged["fold"] != fold_id].sort_values("source_row_id").reset_index(drop=True)
        val_df = merged.loc[merged["fold"] == fold_id].sort_values("source_row_id").reset_index(drop=True)

        X_tr_clean = np.ascontiguousarray(tr_df[FEATURE_COLS].to_numpy(dtype=np.float32))
        y_tr_clean = np.ascontiguousarray(tr_df[TARGET_COL].to_numpy(dtype=np.float64))
        tr_ids = np.ascontiguousarray(tr_df["source_row_id"].to_numpy(dtype=np.int64))

        # Deterministic 20% image_group inner val split for DL04 & DL05
        unique_groups = np.sort(tr_df["image_group"].unique())
        rng = np.random.default_rng(42)
        perm = rng.permutation(len(unique_groups))
        n_iv_groups = max(1, int(round(len(unique_groups) * 0.20)))
        iv_groups = set(unique_groups[perm[:n_iv_groups]])
        inner_train_mask = np.ascontiguousarray(~tr_df["image_group"].isin(iv_groups).to_numpy(dtype=bool))

        clean_npz = folds_dir / f"fold_{fold_id}_train_clean.npz"
        np.savez(
            clean_npz,
            X_tr_clean=X_tr_clean,
            y_tr_clean=y_tr_clean,
            source_row_id=tr_ids,
            inner_train_mask=inner_train_mask,
        )

        # Fresh fold-local AU04 with namespace=80023
        X_tr_aug, params_df = generate_m08a_augmented_profiles(X_tr_clean, fold_id=fold_id, policy_code="AU04")
        X_tr_aug_2x = np.ascontiguousarray(np.vstack([X_tr_clean, X_tr_aug]), dtype=np.float32)
        y_tr_aug_2x = np.ascontiguousarray(np.concatenate([y_tr_clean, y_tr_clean]), dtype=np.float64)
        aug_ids_2x = np.ascontiguousarray(np.concatenate([tr_ids, tr_ids]), dtype=np.int64)

        aug_npz = folds_dir / f"fold_{fold_id}_train_AU04.npz"
        np.savez(
            aug_npz,
            X_tr_aug_only=X_tr_aug,
            X_tr_full=X_tr_aug_2x,
            y_tr_full=y_tr_aug_2x,
            source_row_id=aug_ids_2x,
        )
        aug_records.append({
            "fold": fold_id,
            "policy_code": "AU04",
            "namespace": M08A_AUG_NAMESPACE,
            "base_seed": BASE_SEED,
            "n_clean_rows": int(X_tr_clean.shape[0]),
            "n_aug_only_rows": int(X_tr_aug.shape[0]),
            "n_total_2x_rows": int(X_tr_aug_2x.shape[0]),
            "clean_array_sha256": array_sha256(X_tr_clean),
            "aug_only_array_sha256": array_sha256(X_tr_aug),
            "full_2x_array_sha256": array_sha256(X_tr_aug_2x),
            "y_clean_sha256": array_sha256(y_tr_clean),
            "y_2x_sha256": array_sha256(y_tr_aug_2x),
            "inner_train_rows": int(inner_train_mask.sum()),
            "inner_val_rows": int((~inner_train_mask).sum()),
            "mean_a_contrast": float(params_df["a_contrast"].mean()),
            "mean_b_brightness": float(params_df["b_brightness"].mean()),
            "mean_sigma_noise": float(params_df["sigma_noise"].mean()),
        })

        # Held-out validation matrices: CLEAN + P01..P16
        X_val_clean = np.ascontiguousarray(val_df[FEATURE_COLS].to_numpy(dtype=np.float32))
        y_val = np.ascontiguousarray(val_df[TARGET_COL].to_numpy(dtype=np.float64))
        val_ids = np.ascontiguousarray(val_df["source_row_id"].to_numpy(dtype=np.int64))
        y_val_sha = array_sha256(y_val)
        val_ids_sha = array_sha256(val_ids)

        # CLEAN
        clean_eval_npz = eval_dir / f"fold_{fold_id}__CLEAN.npz"
        np.savez(clean_eval_npz, X_val=X_val_clean, y_val=y_val, source_row_id=val_ids)
        eval_records.append({
            "fold": fold_id,
            "condition_id": "CLEAN",
            "family": "clean",
            "n_rows": int(X_val_clean.shape[0]),
            "array_sha256": array_sha256(X_val_clean),
            "y_val_sha256": y_val_sha,
            "source_row_id_sha256": val_ids_sha,
            "npz_path": clean_eval_npz.relative_to(run_dir).as_posix(),
        })

        # P01..P16
        for cond in all_conds:
            cid = cond["id"]
            fn_name = cond["fn"]
            params = dict(cond.get("params", {}))
            X_pert = np.ascontiguousarray(FN_MAP[fn_name](X_val_clean, **params), dtype=np.float32)
            assert X_pert.shape == X_val_clean.shape
            assert np.isfinite(X_pert).all()
            assert float(X_pert.min()) >= 0.0 and float(X_pert.max()) <= 255.0

            pert_npz = eval_dir / f"fold_{fold_id}__{cid}.npz"
            np.savez(pert_npz, X_val=X_pert, y_val=y_val, source_row_id=val_ids)
            eval_records.append({
                "fold": fold_id,
                "condition_id": cid,
                "family": FAMILY_MAP.get(fn_name, fn_name),
                "n_rows": int(X_pert.shape[0]),
                "array_sha256": array_sha256(X_pert),
                "y_val_sha256": y_val_sha,
                "source_row_id_sha256": val_ids_sha,
                "npz_path": pert_npz.relative_to(run_dir).as_posix(),
            })

    assert len(eval_records) == 51, f"Expected 51 canonical eval matrices, got {len(eval_records)}"
    pd.DataFrame(eval_records).to_csv(run_dir / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv", index=False)

    (run_dir / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml").write_text(
        yaml.safe_dump({"namespace": M08A_AUG_NAMESPACE, "base_seed": BASE_SEED, "folds": aug_records}, sort_keys=False),
        encoding="utf-8",
    )

    frozen_pert = {
        "version": pert_reg["version"],
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "seed": pert_reg["seed"],
        "intensity_bounds": pert_reg["intensity_bounds"],
        "clean_condition_id": "CLEAN",
        "conditions": all_conds,
    }
    (run_dir / "data_prep" / "M08A_FROZEN_PERTURBATION_REGISTER.yaml").write_text(
        yaml.safe_dump(frozen_pert, sort_keys=False),
        encoding="utf-8",
    )
    print(json.dumps({"eval_matrices": len(eval_records), "aug_folds": aug_records}, indent=2))


if __name__ == "__main__":
    main()
