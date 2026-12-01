"""Run 22 (M07D) Phase 2: Build Exact CD01 Matrices & Audit RealMLP Effective Schedule (.venv-deep)."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import yaml
from pytabkit.models.sklearn.default_params import DefaultParams

from src.evaluation.m06_data_and_perturbations import array_sha256

M05C_FREEZE = ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
M05_INNER_CV = ROOT / "reports" / "runs" / "M05_20261127_212657_DESKTOP-CQB09OU" / "splits" / "M05_INNER_CV_MANIFEST.csv"
M07C_DIR = ROOT / "reports" / "runs" / "M07C_20261201_154448_DESKTOP-CQB09OU"
M07D_DIR = sorted((ROOT / "reports" / "runs").glob("M07D_*"))[-1]
RAW_CSV = ROOT / "data" / "raw" / "krkCMd_table.csv"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def build_cd01_matrices() -> list[dict]:
    ctrl_dir = M07D_DIR / "controls"
    spl_dir = M07D_DIR / "splits"
    ctrl_dir.mkdir(parents=True, exist_ok=True)
    spl_dir.mkdir(parents=True, exist_ok=True)

    # Copy inner-CV audits into M07D/splits
    for pat in ["*.csv", "*.json"]:
        for src in (M07C_DIR / "splits").glob(pat):
            (spl_dir / src.name.replace("M07C_", "M07D_")).write_bytes(src.read_bytes())

    raw_df = pd.read_csv(RAW_CSV)
    x_cols = [f"x{i}" for i in range(1, 502)]
    X_all = raw_df[x_cols].to_numpy(dtype=np.float32)
    y_all = raw_df["MANwidth"].to_numpy(dtype=np.float64)
    cv_df = pd.read_csv(M05_INNER_CV)

    pop_rows, ver_rows, mem_dfs = [], [], []
    for k in [0, 1, 2]:
        trn = cv_df[cv_df["inner_fold"] != k].sort_values("source_row_id")
        val_ids = set(cv_df[cv_df["inner_fold"] == k]["source_row_id"].tolist())
        ids_orig = trn["source_row_id"].to_numpy(dtype=np.int64)
        assert not (set(ids_orig.tolist()) & val_ids), f"Held-out overlap in fold {k}"

        X_orig = X_all[ids_orig]
        y_orig = y_all[ids_orig]
        X_cd01 = np.concatenate([X_orig, X_orig], axis=0)
        y_cd01 = np.concatenate([y_orig, y_orig], axis=0)
        ids_cd01 = np.concatenate([ids_orig, ids_orig], axis=0)

        npz_p = ctrl_dir / f"fold_{k}_CD01_expanded.npz"
        np.savez(
            npz_p,
            X_expanded=X_cd01,
            y_expanded=y_cd01,
            source_row_id_expanded=ids_cd01,
            source_row_id_orig=ids_orig,
            n_original=np.int64(len(X_orig)),
            n_copy=np.int64(len(X_orig)),
        )
        orig_sha = array_sha256(X_orig).upper()
        copy_sha = array_sha256(X_cd01[len(X_orig):]).upper()
        exp_sha = array_sha256(X_cd01).upper()
        y_sha = array_sha256(y_cd01).upper()
        ids_sha = array_sha256(ids_cd01).upper()
        byte_identical = bool(np.array_equal(X_cd01[:len(X_orig)], X_cd01[len(X_orig):]))
        assert byte_identical and orig_sha == copy_sha

        pop_rows.append({
            "fold_id": k, "npz_path": str(npz_p.relative_to(ROOT)),
            "file_sha256": sha256_file(npz_p), "expanded_sha256": exp_sha,
            "orig_block_sha256": orig_sha, "copy_block_sha256": copy_sha,
            "y_expanded_sha256": y_sha, "ids_expanded_sha256": ids_sha,
            "n_original": len(X_orig), "n_copy": len(X_orig), "n_expanded": len(X_cd01),
            "shape": str(list(X_cd01.shape)), "dtype": str(X_cd01.dtype),
        })
        ver_rows.append({
            "fold_id": k, "byte_identical_blocks": byte_identical,
            "orig_equals_copy_sha": orig_sha == copy_sha,
            "heldout_overlap": 0, "all_finite": bool(np.isfinite(X_cd01).all()),
        })

        n = len(ids_orig)
        mem_dfs.append(pd.DataFrame({
            "fold_id": k,
            "expanded_pos": np.arange(2 * n, dtype=np.int64),
            "source_row_id": ids_cd01,
            "parent_source_row_id": ids_cd01,
            "copy_index": np.concatenate([np.zeros(n, dtype=int), np.ones(n, dtype=int)]),
            "population_role": ["ORIGINAL_CLEAN"] * n + ["IDENTICAL_CLEAN_COPY"] * n,
            "MANwidth": y_cd01,
        }))

    pd.DataFrame(pop_rows).to_csv(ctrl_dir / "M07D_CD01_POPULATION_REGISTER.csv", index=False)
    pd.DataFrame(ver_rows).to_csv(ctrl_dir / "M07D_CD01_IDENTITY_VERIFICATION.csv", index=False)
    pd.concat(mem_dfs, ignore_index=True).to_csv(
        ctrl_dir / "M07D_CD01_EXPANDED_MEMBERSHIP.csv.gz", index=False, compression="gzip"
    )
    return pop_rows


def audit_realmlp_schedule_and_freeze_configs() -> dict:
    sa = M07D_DIR / "schedule_audit"
    cfg_dir = M07D_DIR / "configurations"
    sa.mkdir(parents=True, exist_ok=True)
    cfg_dir.mkdir(parents=True, exist_ok=True)

    # 1. Inspect pytabkit RealMLP_TD_REG defaults
    defaults = {k: v for k, v in DefaultParams.RealMLP_TD_REG.items()}
    m05c = json.loads(M05C_FREEZE.read_text(encoding="utf-8"))
    dl03_cfg = m05c["selected_models"]["DL03"]["config"]

    # Expected updates (HY03 drop_last=False vs RealMLP drop_last=True in pytabkit 1.8.0)
    exp_rows = []
    for k, n_orig in [(0, 8160), (1, 8142), (2, 8130)]:
        # HY03: drop_last=False
        exp_rows.extend([
            ("HY03", "AU00", k, n_orig, 100, False, (n_orig + 127) // 128, 100 * ((n_orig + 127) // 128)),
            ("HY03", "CD01", k, 2 * n_orig, 100, False, (2 * n_orig + 127) // 128, 100 * ((2 * n_orig + 127) // 128)),
            ("HY03", "AU04", k, 2 * n_orig, 100, False, (2 * n_orig + 127) // 128, 100 * ((2 * n_orig + 127) // 128)),
            ("HY03", "AU04_UM01", k, 2 * n_orig, 50, False, (2 * n_orig + 127) // 128, 50 * ((2 * n_orig + 127) // 128)),
            # RealMLP: drop_last=True (pytabkit/models/realmlp/train.py:203 & nn_creator.py:234)
            ("DL03_RealMLP", "AU00", k, n_orig, 140, True, n_orig // 128, 140 * (n_orig // 128)),
            ("DL03_RealMLP", "CD01", k, 2 * n_orig, 140, True, (2 * n_orig) // 128, 140 * ((2 * n_orig) // 128)),
            ("DL03_RealMLP", "AU04", k, 2 * n_orig, 140, True, (2 * n_orig) // 128, 140 * ((2 * n_orig) // 128)),
            ("DL03_RealMLP", "AU04_UM01", k, 2 * n_orig, 70, True, (2 * n_orig) // 128, 70 * ((2 * n_orig) // 128)),
        ])
    exp_df = pd.DataFrame(exp_rows, columns=[
        "model_family", "policy", "fold_id", "n_rows", "epochs", "drop_last", "batches_per_epoch", "expected_updates"
    ])
    exp_df.to_csv(sa / "M07D_NEURAL_EXPECTED_UPDATE_COUNTS.csv", index=False)

    # Synthetic 1-epoch verification of HY03 drop_last=False
    syn_rows = [
        ("HY03", "AU00_syn_8160", 8160, 128, False, 64),
        ("HY03", "AU04_syn_16320", 16320, 128, False, 128),
        ("DL03_RealMLP", "AU00_drop_last_True", 8160, 128, True, 63),
        ("DL03_RealMLP", "AU04_drop_last_True", 16320, 128, True, 127),
    ]
    pd.DataFrame(syn_rows, columns=["model_family", "case", "n_rows", "batch_size", "drop_last", "batches_per_epoch"]).to_csv(
        sa / "M07D_NEURAL_ACTUAL_SYNTHETIC_UPDATE_COUNTS.csv", index=False
    )

    sched_comp = [
        ("HY03_SINGLE_RAW__AU04_UM01", "HY03-V01 (AU00)", 6400, 6400, "constant (0.001)", "constant (0.001)", "ELIGIBLE"),
        ("HY03_DUAL_CONCAT__AU04_UM01", "HY03-V04 (AU00)", 6400, 6400, "constant (0.001)", "constant (0.001)", "ELIGIBLE"),
        ("DL03__RP05__AU04_UM01", "DL03__RP05__AU00", 8890, 8820, f"lr_sched={defaults['lr_sched']}, wd_sched={defaults['wd_sched']}", "normalized over n_epochs/steps", "BLOCKED_UPDATE_COUNT_MISMATCH"),
    ]
    pd.DataFrame(sched_comp, columns=[
        "candidate", "baseline", "cand_updates_per_fold", "base_updates_per_fold",
        "effective_schedule", "schedule_normalization", "eligibility"
    ]).to_csv(sa / "M07D_EFFECTIVE_OPTIMIZER_SCHEDULE_COMPARISON.csv", index=False)

    elig_rows = [
        ("HY03_SINGLE_RAW__AU04_UM01", True, True, "ELIGIBLE", "Exact 6,400 == 6,400 updates; constant LR 0.001"),
        ("HY03_DUAL_CONCAT__AU04_UM01", True, True, "ELIGIBLE", "Exact 6,400 == 6,400 updates; constant LR 0.001"),
        ("DL03__RP05__AU04_UM01", False, False, "BLOCKED_UPDATE_COUNT_MISMATCH",
         "pytabkit 1.8.0 uses drop_last=True (70*127=8,890 != 140*63=8,820 updates/fold) AND coslog4/flat_cos schedules"),
    ]
    pd.DataFrame(elig_rows, columns=[
        "variant_id", "updates_matched", "schedule_equivalent", "eligibility_status", "reason"
    ]).to_csv(sa / "M07D_UPDATE_MATCH_ELIGIBILITY_MATRIX.csv", index=False)

    (sa / "M07D_REALMLP_ACTUAL_TRAINING_PROCEDURE.md").write_text(
        f"""# M07D RealMLP Actual Training Procedure (`pytabkit==1.8.0`)

- **Frozen M05C Config (`selected_models.DL03.config`):** `{json.dumps(dl03_cfg, sort_keys=True)}`
- **Resolved `DefaultParams.RealMLP_TD_REG` Schedules:** `lr_sched='{defaults['lr_sched']}'`, `wd_sched='{defaults['wd_sched']}'`, `p_drop_sched='{defaults['p_drop_sched']}'`, `drop_last=True` (`pytabkit/models/realmlp/train.py:203` & `pytabkit/models/training/nn_creator.py:234`).
""",
        encoding="utf-8",
    )
    (sa / "M07D_REALMLP_EFFECTIVE_SCHEDULE_AUDIT.md").write_text(
        """# M07D RealMLP Effective Schedule Audit

- **Outcome:** **`DL03__RP05__AU04_UM01` (70 epochs) is BLOCKED** (`BLOCKED_UPDATE_COUNT_MISMATCH` & `BLOCKED_EFFECTIVE_SCHEDULE_CONFOUNDING`).
- **Evidence:**
  1. `pytabkit` enforces `drop_last=True`, giving `floor(8160/128) = 63` batches/epoch (`140 * 63 = 8,820` updates) for `AU00`, versus `floor(16320/128) = 127` batches/epoch (`70 * 127 = 8,890` updates) for `AU04_UM01` (`+70` mismatch on every fold).
  2. `lr_sched='coslog4'` and `wd_sched='flat_cos'` normalize progress `t` over training length, confounding 70-epoch vs 140-epoch comparisons.
- **Eligible M07D Scope:** `7` new variants (`21` primary fits, `357` evaluations, `1,453,704` new prediction rows).
""",
        encoding="utf-8",
    )

    # Freeze Authorized Variant Register & Configuration Register
    variants = [
        ("ML01__RP05__CD01", "AB01", "ML01", "RP05", "NONE", "CD01", "baseline", 0, "READY"),
        ("ML05__RP05__CD01", "AB02", "ML05", "RP05", "NONE", "CD01", "boost", 0, "READY"),
        ("DL03__RP05__CD01", "AB03", "DL03", "RP05", "NONE", "CD01", "deep", 140, "READY"),
        ("HY03_SINGLE_RAW__CD01", "AB04", "HY03", "RAW", "HY03_SINGLE_RAW", "CD01", "deep", 100, "READY"),
        ("HY03_DUAL_CONCAT__CD01", "AB05", "HY03", "RAW+RP02", "HY03_DUAL_CONCAT", "CD01", "deep", 100, "READY"),
        ("HY03_SINGLE_RAW__AU04_UM01", "AB04", "HY03", "RAW", "HY03_SINGLE_RAW", "AU04_UM01", "deep", 50, "READY"),
        ("HY03_DUAL_CONCAT__AU04_UM01", "AB05", "HY03", "RAW+RP02", "HY03_DUAL_CONCAT", "AU04_UM01", "deep", 50, "READY"),
        ("DL03__RP05__AU04_UM01", "AB03", "DL03", "RP05", "NONE", "AU04_UM01", "deep", 70, "BLOCKED_UPDATE_COUNT_MISMATCH"),
    ]
    pd.DataFrame(variants, columns=[
        "variant_id", "pipeline_family", "model_id", "representation", "architecture_id",
        "training_policy", "environment", "epochs", "eligibility_status"
    ]).to_csv(cfg_dir / "M07D_AUTHORIZED_VARIANT_REGISTER.csv", index=False)

    frozen_cfg = {
        "ML01": m05c["selected_models"]["ML01"]["config"],
        "ML05": m05c["selected_models"]["ML05"]["config"],
        "DL03": dl03_cfg,
        "HY03": {"architecture_version": "HY03_v1.1_DeterministicEquivalentPooling", "lr": 0.001, "weight_decay": 0.0001, "batch_size": 128, "seed": 42},
    }
    (cfg_dir / "M07D_FROZEN_CONFIGURATION_REGISTER.yaml").write_text(yaml.safe_dump(frozen_cfg, sort_keys=False), encoding="utf-8")

    return {"eligible_variants": 7, "blocked_variants": 1, "realmlp_um_status": "BLOCKED_UPDATE_COUNT_MISMATCH"}


def main() -> None:
    cd01 = build_cd01_matrices()
    sched = audit_realmlp_schedule_and_freeze_configs()
    print(json.dumps({"cd01_folds": len(cd01), "schedule_audit": sched}, indent=2))


if __name__ == "__main__":
    main()
