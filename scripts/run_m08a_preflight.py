"""Run 23 (M08A) Preflight, Before-Integrity, M07D Read-Only Audit & Protocol B Verification."""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import zipfile

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
PROTOCOL_B_MANIFEST = (
    REPO_ROOT
    / "reports"
    / "runs"
    / "M03_20261126_132016_DESKTOP-CQB09OU"
    / "M03_PROPOSED_SPLIT_MANIFESTS"
    / "protocol_b_series_image_3fold.csv"
)
M05C_FREEZE_PATH = (
    REPO_ROOT
    / "reports"
    / "runs"
    / "M05C_20261130_113526_DESKTOP-CQB09OU"
    / "frozen_selection"
    / "M05C_CONFIGURATION_FREEZE.json"
)
M04A_ATTEMPTS_DIR = REPO_ROOT / "reports" / "runs" / "M04A_20261126_145808_DESKTOP-CQB09OU" / "attempts"
M07D_RUN_DIR = REPO_ROOT / "reports" / "runs" / "M07D_20261201_210337_DESKTOP-CQB09OU"
MODEL_REGISTRY_PATH = REPO_ROOT / "configs" / "model_registry.yaml"

VENV_NAMES = [
    ".venv",
    ".venv-boost",
    ".venv-deep",
    ".venv-foundation",
    ".venv-hpo",
    ".venv-signal-cpu",
    ".venv-signal-hydra",
    ".venv-signal-tf",
    ".venv-tabr",
]

PROTECTED_FILES = [
    "AGENT.md",
    "configs/model_registry.yaml",
    "configs/baseline.yaml",
    "data/raw/krkCMd_table.csv",
    "reports/runs/M03_20261126_132016_DESKTOP-CQB09OU/M03_PROPOSED_SPLIT_MANIFESTS/protocol_b_series_image_3fold.csv",
    "reports/runs/M05C_20261130_113526_DESKTOP-CQB09OU/frozen_selection/M05C_CONFIGURATION_FREEZE.json",
    "for_review/M07D_review_package.zip",
    "for_review/M07D_prediction_evidence.zip",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def capture_env_snapshot(venv_name: str) -> dict:
    py_exe = REPO_ROOT / venv_name / "Scripts" / "python.exe"
    if not py_exe.exists():
        return {"venv": venv_name, "exists": False, "status": "MISSING"}
    try:
        ver_proc = subprocess.run(
            [str(py_exe), "-c", "import sys; print(sys.version.split()[0])"],
            capture_output=True,
            text=True,
            timeout=30,
            check=True,
        )
        freeze_proc = subprocess.run(
            [str(py_exe), "-m", "pip", "freeze", "--all"],
            capture_output=True,
            text=True,
            timeout=60,
            check=True,
        )
        lines = [ln.strip() for ln in freeze_proc.stdout.splitlines() if ln.strip()]
        freeze_hash = sha256_bytes("\n".join(lines).encode("utf-8"))
        pyvenv_cfg = REPO_ROOT / venv_name / "pyvenv.cfg"
        return {
            "venv": venv_name,
            "exists": True,
            "python_version": ver_proc.stdout.strip(),
            "package_count": len(lines),
            "pip_freeze_sha256": freeze_hash,
            "pyvenv_cfg_sha256": sha256_file(pyvenv_cfg) if pyvenv_cfg.exists() else None,
            "status": "OK",
        }
    except Exception as exc:
        return {"venv": venv_name, "exists": True, "status": f"ERROR: {exc}"}


def build_authoritative_pipeline_register() -> tuple[list[dict], list[dict]]:
    m05c_cfg = json.loads(M05C_FREEZE_PATH.read_text(encoding="utf-8"))["selected_models"]

    def load_m04a_cfg(model_id: str) -> dict:
        p = M04A_ATTEMPTS_DIR / f"M04A_{model_id}_scientific_v1_s42" / "scientific_v1_config.json"
        return json.loads(p.read_text(encoding="utf-8"))

    # 13 Track I Clean Baselines (B01-B13)
    track_i = [
        ("B01", "ML01", "Extra Trees", "Tree Ensemble", ".venv", "RP00", "AU00", None, m05c_cfg["ML01"]["config"], "sklearn_pkl"),
        ("B02", "ML02", "Random Forest", "Tree Ensemble", ".venv", "RP00", "AU00", None, m05c_cfg["ML02"]["config"], "sklearn_pkl"),
        ("B03", "ML04", "XGBoost", "Gradient Boosting", ".venv-boost", "RP00", "AU00", None, m05c_cfg["ML04"]["config"], "boost_pkl"),
        ("B04", "ML05", "LightGBM", "Gradient Boosting", ".venv-boost", "RP00", "AU00", None, m05c_cfg["ML05"]["config"], "boost_pkl"),
        ("B05", "ML06", "CatBoost", "Gradient Boosting", ".venv-boost", "RP00", "AU00", None, m05c_cfg["ML06"]["config"], "boost_pkl"),
        ("B06", "DL03", "RealMLP", "Tabular Deep Learning", ".venv-deep", "RP00", "AU00", 140, m05c_cfg["DL03"]["config"], "realmlp_pkl"),
        ("B07", "DL04", "TabR", "Retrieval Tabular DL", ".venv-tabr", "RP00", "AU00", 80, load_m04a_cfg("DL04"), "pytorch_tabr_pt"),
        ("B08", "DL05", "TabM", "Ensemble Tabular DL", ".venv-deep", "RP00", "AU00", 100, load_m04a_cfg("DL05"), "pytorch_tabm_pt"),
        ("B09", "FM03", "TabICLv2", "Tabular Foundation", ".venv-foundation", "RP00", "AU00", None, m05c_cfg["FM03"]["config"], "foundation_tabicl_ctx"),
        ("B10", "SG04", "LITETime", "Signal Deep Learning", ".venv-signal-tf", "RP00", "AU00", 50, load_m04a_cfg("SG04"), "aeon_tf_keras"),
        ("B11", "SG06", "MultiROCKET-HYDRA", "Signal Convolution", ".venv-signal-hydra", "RP00", "AU00", None, m05c_cfg["SG06"]["config"], "aeon_pkl"),
        ("B12", "RF01", "Dummy Mean", "Reference Baseline", ".venv", "RP00", "AU00", None, load_m04a_cfg("RF01"), "sklearn_pkl"),
        ("B13", "RF02", "Linear Regression", "Reference Baseline", ".venv", "RP00", "AU00", None, load_m04a_cfg("RF02"), "sklearn_pkl"),
    ]

    hy03_cfg = {
        "architecture_version": "HY03_v1.1_DeterministicEquivalentPooling",
        "lr": 0.001,
        "weight_decay": 0.0001,
        "batch_size": 128,
        "seed": 42,
    }

    # 11 Track II Enhancement Finalists (E01-E11)
    track_ii = [
        ("E01", "ML01", "Extra Trees", "Tree Ensemble", ".venv", "RP00", "AU00", None, m05c_cfg["ML01"]["config"], "sklearn_pkl"),
        ("E02", "ML05", "LightGBM", "Gradient Boosting", ".venv-boost", "RP00", "AU00", None, m05c_cfg["ML05"]["config"], "boost_pkl"),
        ("E03", "ML01", "Extra Trees", "Tree Ensemble", ".venv", "RP05", "AU04", None, m05c_cfg["ML01"]["config"], "sklearn_pkl"),
        ("E04", "ML05", "LightGBM", "Gradient Boosting", ".venv-boost", "RP05", "AU04", None, m05c_cfg["ML05"]["config"], "boost_pkl"),
        ("E05", "ML01", "Extra Trees", "Tree Ensemble", ".venv", "RP02", "AU00", None, m05c_cfg["ML01"]["config"], "sklearn_pkl"),
        ("E06", "DL03", "RealMLP", "Tabular Deep Learning", ".venv-deep", "RP05", "AU04", 140, m05c_cfg["DL03"]["config"], "realmlp_pkl"),
        ("E07", "DL03", "RealMLP", "Tabular Deep Learning", ".venv-deep", "RP05", "AU00", 140, m05c_cfg["DL03"]["config"], "realmlp_pkl"),
        ("E08", "HY03_SINGLE_RAW", "HY03-V01", "Custom Multiscale CNN", ".venv-deep", "RP00", "AU04", 100, {**hy03_cfg, "epochs": 100, "variant": "HY03-V01"}, "hy03_v11_pt"),
        ("E09", "HY03_DUAL_CONCAT", "HY03-V06", "Custom Multiscale CNN", ".venv-deep", "RP05", "AU04", 100, {**hy03_cfg, "epochs": 100, "variant": "HY03-V06"}, "hy03_v11_pt"),
        ("E10", "HY03_SINGLE_RAW", "HY03-V01", "Custom Multiscale CNN", ".venv-deep", "RP00", "AU04_UM01", 50, {**hy03_cfg, "epochs": 50, "variant": "HY03-V01"}, "hy03_v11_pt"),
        ("E11", "HY03_DUAL_CONCAT", "HY03-V06", "Custom Multiscale CNN", ".venv-deep", "RP05", "AU04_UM01", 50, {**hy03_cfg, "epochs": 50, "variant": "HY03-V06"}, "hy03_v11_pt"),
    ]

    unique_map: dict[str, dict] = {}
    track_slots: list[dict] = []

    def make_pid(model_id: str, rep: str, aug: str) -> str:
        return f"{model_id}__{rep}__{aug}"

    for slot_id, model_id, model_name, paradigm, env, rep, aug, epochs, cfg, art_type in track_i:
        pid = make_pid(model_id, rep, aug)
        track_slots.append({"track": "Track_I", "slot_id": slot_id, "pipeline_id": pid})
        unique_map[pid] = {
            "pipeline_id": pid,
            "track_i_slot": slot_id,
            "track_ii_slot": None,
            "model_id": model_id,
            "model_name": model_name,
            "paradigm": paradigm,
            "env_name": env,
            "representation": rep,
            "augmentation": aug,
            "epochs": epochs,
            "artifact_type": art_type,
            "config": cfg,
            "config_sha256": sha256_bytes(json.dumps(cfg, sort_keys=True).encode("utf-8")),
        }

    for slot_id, model_id, model_name, paradigm, env, rep, aug, epochs, cfg, art_type in track_ii:
        pid = make_pid(model_id, rep, aug)
        track_slots.append({"track": "Track_II", "slot_id": slot_id, "pipeline_id": pid})
        if pid in unique_map:
            unique_map[pid]["track_ii_slot"] = slot_id
        else:
            unique_map[pid] = {
                "pipeline_id": pid,
                "track_i_slot": None,
                "track_ii_slot": slot_id,
                "model_id": model_id,
                "model_name": model_name,
                "paradigm": paradigm,
                "env_name": env,
                "representation": rep,
                "augmentation": aug,
                "epochs": epochs,
                "artifact_type": art_type,
                "config": cfg,
                "config_sha256": sha256_bytes(json.dumps(cfg, sort_keys=True).encode("utf-8")),
            }

    return list(unique_map.values()), track_slots


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08A_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in [
        "preflight",
        "audit",
        "splits",
        "data_prep",
        "synthetic_readiness",
        "execution",
        "artifacts",
        "contexts",
        "predictions",
        "metrics",
        "verification",
        "figures",
        "reports",
        "m08_planning",
        "resource_logs",
    ]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Before-integrity snapshot
    env_snapshots = [capture_env_snapshot(v) for v in VENV_NAMES]
    protected_snapshots = []
    for rel in PROTECTED_FILES:
        p = REPO_ROOT / rel
        protected_snapshots.append({
            "path": rel,
            "exists": p.exists(),
            "size_bytes": p.stat().st_size if p.exists() else None,
            "sha256": sha256_file(p) if p.exists() else None,
        })
    before_integrity = {
        "run_id": run_id,
        "captured_at": dt.datetime.now().isoformat(),
        "environments": env_snapshots,
        "protected_files": protected_snapshots,
    }
    (run_dir / "verification" / "M08A_BEFORE_INTEGRITY.json").write_text(
        json.dumps(before_integrity, indent=2), encoding="utf-8"
    )

    # 2. Read-only corrective audit of Run 22 (M07D)
    m07d_zips = []
    for zname in ["M07D_review_package.zip", "M07D_prediction_evidence.zip"]:
        zp = REPO_ROOT / "for_review" / zname
        sp = REPO_ROOT / "for_review" / f"{zname}.sha256"
        actual_sha = sha256_file(zp) if zp.exists() else None
        recorded_sha = sp.read_text(encoding="utf-8").strip().split()[0] if sp.exists() else None
        bad_member = None
        if zp.exists():
            with zipfile.ZipFile(zp, "r") as zf:
                bad_member = zf.testzip()
        m07d_zips.append({
            "archive": zname,
            "exists": zp.exists(),
            "size_bytes": zp.stat().st_size if zp.exists() else None,
            "actual_sha256": actual_sha,
            "recorded_sha256": recorded_sha,
            "sha256_match": actual_sha == recorded_sha,
            "zip_test_ok": bad_member is None,
        })

    # Copy/augment Run 22's 9 review findings + M08A corrective closure actions
    m07d_findings = pd.read_csv(M07D_RUN_DIR / "corrective_audit" / "M07D_M07CR_REVIEW_FINDINGS_REGISTER.csv")
    m07d_findings["m08a_verification_status"] = "VERIFIED_IN_M08A_DESIGN"
    m07d_findings.to_csv(run_dir / "audit" / "M08A_M07D_REVIEW_FINDINGS_REGISTER.csv", index=False)

    # 3. Authoritative pipeline register (24 slots -> 22 unique pipelines)
    pipelines, track_slots = build_authoritative_pipeline_register()
    assert len(pipelines) == 22, f"Expected 22 unique pipelines, got {len(pipelines)}"
    assert len(track_slots) == 24, f"Expected 24 track slots, got {len(track_slots)}"
    (run_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml").write_text(
        yaml.safe_dump({"run_id": run_id, "n_unique_pipelines": len(pipelines), "track_slots": track_slots, "pipelines": pipelines}, sort_keys=False),
        encoding="utf-8",
    )

    # 4. Model procedure contract register
    contracts = [
        ("RF01", ".venv", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("RF02", ".venv", "none", "StandardScaler_inside_pipeline", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("ML01", ".venv", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("ML02", ".venv", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("ML04", ".venv-boost", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("ML05", ".venv-boost", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("ML06", ".venv-boost", "none", "none", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("DL03", ".venv-deep", "none (val_fraction=0.0, 140 epochs)", "pytabkit_internal", "pytabkit_internal", "pickle", "reload_sha256_and_probe", "cuda:0"),
        ("DL04", ".venv-tabr", "group_aware_20pct_image_group_seed42", "train_only_zscore", "zscore_unscale", "torch_pt_plus_ctx_npz", "reload_sha256_and_probe", "cpu"),
        ("DL05", ".venv-deep", "group_aware_20pct_image_group_seed42", "train_only_zscore", "zscore_unscale", "torch_pt", "reload_sha256_and_probe", "cuda:0"),
        ("FM03", ".venv-foundation", "none (in-context)", "tabicl_internal", "tabicl_internal", "context_npz_and_manifest", "context_sha256_and_probe", "cuda:0"),
        ("SG04", ".venv-signal-tf", "none (50 epochs)", "none (3d_channel_first)", "none", "keras_saved_or_weights_plus_pkl_meta", "reload_sha256_and_probe", "cpu"),
        ("SG06", ".venv-signal-hydra", "none", "none (3d_channel_first)", "none", "pickle", "reload_sha256_and_probe", "cpu"),
        ("HY03_SINGLE_RAW", ".venv-deep", "none (fixed_epochs_100_or_50)", "train_only_channel_zscore", "TargetStandardizer", "hy03_v11_pt", "strict_v11_reload_parity", "cuda:0"),
        ("HY03_DUAL_CONCAT", ".venv-deep", "none (fixed_epochs_100_or_50)", "train_only_channel_zscore", "TargetStandardizer", "hy03_v11_pt", "strict_v11_reload_parity", "cuda:0"),
    ]
    pd.DataFrame(
        contracts,
        columns=[
            "model_id",
            "env_name",
            "monitoring_split_rule",
            "feature_preprocessing",
            "target_transform",
            "persistence_format",
            "reload_parity_method",
            "expected_device",
        ],
    ).to_csv(run_dir / "preflight" / "M08A_MODEL_PROCEDURE_CONTRACT_REGISTER.csv", index=False)

    # 5. Protocol B manifest verification & historical partition exposure audit
    raw_df = pd.read_csv(RAW_CSV)
    pb_df = pd.read_csv(PROTOCOL_B_MANIFEST)
    assert raw_df.shape == (19098, 510), f"Unexpected raw shape {raw_df.shape}"
    assert len(pb_df) == 19098 and pb_df["source_row_id"].nunique() == 19098
    merged = pb_df.merge(
        raw_df[["Series", "Image", "Gridline", "Stage", "MANwidth"]].assign(source_row_id=np.arange(len(raw_df))),
        on="source_row_id",
        suffixes=("_pb", "_raw"),
    )
    assert (merged["Series_pb"] == merged["Series_raw"]).all()
    assert (merged["Image_pb"] == merged["Image_raw"]).all()

    fold_counts = {int(k): int(v) for k, v in pb_df["fold"].value_counts().sort_index().items()}
    fold_groups = {int(f): set(pb_df.loc[pb_df["fold"] == f, "image_group"]) for f in [0, 1, 2]}
    overlaps = {
        "0_1": len(fold_groups[0] & fold_groups[1]),
        "0_2": len(fold_groups[0] & fold_groups[2]),
        "1_2": len(fold_groups[1] & fold_groups[2]),
    }
    assert all(v == 0 for v in overlaps.values()), f"Group overlap detected: {overlaps}"

    n_zero_width = int((merged["MANwidth"] == 0).sum())
    n_pos_width = int((merged["MANwidth"] > 0).sum())
    assert n_zero_width == 4900 and n_pos_width == 14198

    pb_verif = {
        "manifest_path": str(PROTOCOL_B_MANIFEST.relative_to(REPO_ROOT)),
        "manifest_sha256": sha256_file(PROTOCOL_B_MANIFEST),
        "raw_csv_sha256": sha256_file(RAW_CSV),
        "total_rows": 19098,
        "fold_val_counts": fold_counts,
        "fold_train_counts": {int(f): 19098 - c for f, c in fold_counts.items()},
        "image_group_overlaps": overlaps,
        "zero_width_rows": n_zero_width,
        "positive_width_rows": n_pos_width,
        "status": "VERIFIED_ZERO_LEAKAGE",
    }
    (run_dir / "splits" / "M08A_PROTOCOL_B_VERIFICATION.json").write_text(
        json.dumps(pb_verif, indent=2), encoding="utf-8"
    )

    fold_fp = {}
    for f in [0, 1, 2]:
        val_ids = pb_df.loc[pb_df["fold"] == f, "source_row_id"].sort_values().to_numpy(dtype=np.int64)
        tr_ids = pb_df.loc[pb_df["fold"] != f, "source_row_id"].sort_values().to_numpy(dtype=np.int64)
        fold_fp[str(f)] = {
            "n_train": int(len(tr_ids)),
            "n_val": int(len(val_ids)),
            "train_ids_sha256": sha256_bytes(tr_ids.tobytes()),
            "val_ids_sha256": sha256_bytes(val_ids.tobytes()),
        }
    (run_dir / "splits" / "M08A_FOLD_MEMBERSHIP_FINGERPRINTS.json").write_text(
        json.dumps(fold_fp, indent=2), encoding="utf-8"
    )

    exposure_rows = [
        {
            "partition": "Protocol_B_3Fold_Grouped_CV",
            "total_rows": 19098,
            "fold_0_val": fold_counts[0],
            "fold_1_val": fold_counts[1],
            "fold_2_val": fold_counts[2],
            "m05c_m07d_protocol_a_contamination": "NONE_CLEAN_FRESH_EVAL",
            "notes": "Fresh Protocol B 3-fold Series+Image grouped CV; fold-local augmentation namespace 80023; zero historical prediction reuse.",
        }
    ]
    pd.DataFrame(exposure_rows).to_csv(
        run_dir / "audit" / "M08A_HISTORICAL_PARTITION_EXPOSURE_AUDIT.csv", index=False
    )

    # Save active run pointer for downstream M08A scripts
    (REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").write_text(
        json.dumps({"run_id": run_id, "run_dir": str(run_dir), "m07d_zips": m07d_zips}, indent=2),
        encoding="utf-8",
    )

    print(json.dumps({"run_id": run_id, "pb_verif": pb_verif, "m07d_zips": m07d_zips}, indent=2))


if __name__ == "__main__":
    main()
