"""Run 25 (M08A-C) Synthetic Probe, Readiness, Resource Feasibility, AU01-AU03 Prep, Label-Free Inputs & Start Gate."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08ac_acceptance import sha256_file
from src.evaluation.m08ac_authorization import build_immutable_allowlist
from src.features.m08a_augmentation import BASE_SEED, M08A_AUG_NAMESPACE, generate_m08a_augmented_profiles


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AC_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_m08a = Path(active["parent_m08a_dir"])

    # 1. Run integration tests and save log
    test_proc = subprocess.run(
        [str(REPO_ROOT / ".venv" / "Scripts" / "python.exe"), str(REPO_ROOT / "tests" / "test_m08ac_governance_and_integration.py")],
        cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    )
    (run_dir / "integration_tests" / "M08AC_INTEGRATION_TEST_EXECUTION_LOG.txt").write_text(
        test_proc.stdout + "\n" + test_proc.stderr, encoding="utf-8"
    )

    # 2. Freeze deterministic synthetic reload probe (64 rows: 60 synthetic + 4 constant)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([42, 90025])))
    x_grid = np.linspace(0.0, 1.0, 501, dtype=np.float64)[None, :]
    synth_60 = 180.0 - 120.0 * np.exp(-((x_grid - 0.5) ** 2) / (2 * 0.04 ** 2)) + rng.normal(0.0, 4.0, size=(60, 501))
    const_4 = np.array([[0.0], [100.0], [200.0], [255.0]], dtype=np.float64) * np.ones((1, 501), dtype=np.float64)
    X_probe = np.clip(np.vstack([synth_60, const_4]), 0.0, 255.0).astype(np.float32)

    probe_npz = run_dir / "synthetic_readiness" / "synthetic_probe.npz"
    np.savez(probe_npz, X_probe=X_probe)
    probe_reg = {
        "seed_sequence": [42, 90025],
        "n_rows": int(X_probe.shape[0]),
        "n_features": int(X_probe.shape[1]),
        "dtype": str(X_probe.dtype),
        "probe_npz_path": str(probe_npz),
        "probe_array_sha256": array_sha256(X_probe),
    }
    (run_dir / "synthetic_readiness" / "M08AC_SYNTHETIC_PROBE_REGISTER.yaml").write_text(
        yaml.safe_dump(probe_reg, sort_keys=False), encoding="utf-8"
    )
    reload_contracts = {
        "models": {
            "ML01": {"tolerance_type": "same_artifact_reload_parity", "absolute_tolerance_um": 1e-5, "units": "um", "provenance": "M08A_ExtraTrees_exact_pickle_reload"},
            "DL03": {"tolerance_type": "same_artifact_reload_parity", "absolute_tolerance_um": 1e-5, "units": "um", "provenance": "M08A_RealMLP_exact_pickle_reload"},
        }
    }
    (run_dir / "synthetic_readiness" / "M08AC_FROZEN_RELOAD_CONTRACTS.yaml").write_text(
        yaml.safe_dump(reload_contracts, sort_keys=False), encoding="utf-8"
    )

    # 3. Synthetic readiness & representative feasibility (ML01 RP02/RP05, DL03 RP05)
    m05c_freeze = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
    allowlist = build_immutable_allowlist(
        m05c_freeze_path=m05c_freeze,
        rep_source_path=REPO_ROOT / "src" / "features" / "m07a_representations.py",
        aug_source_path=REPO_ROOT / "src" / "features" / "m07b_augmentation.py",
    )

    readiness_rows = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        X_syn_tr = rng.uniform(20.0, 220.0, size=(25704, 501)).astype(np.float32)
        y_syn_tr = rng.uniform(0.0, 150.0, size=25704).astype(np.float64)
        syn_tr_npz = tmp / "syn_tr.npz"
        np.savez(syn_tr_npz, X_tr_full=X_syn_tr, y_tr_full=y_syn_tr)

        X_syn_val = rng.uniform(20.0, 220.0, size=(6444, 501)).astype(np.float32)
        syn_ids = np.arange(6444, dtype=np.int64)
        syn_lf_npz = tmp / "syn_lf.npz"
        np.savez(syn_lf_npz, X_val=X_syn_val, source_row_id=syn_ids)

        for pid, scale in [("ML01__RP02__AU04", 1.0), ("ML01__RP05__AU03", 1.0), ("DL03__RP05__AU03", 10.0 / 140.0)]:
            pspec = dict(allowlist["pipelines"][pid])
            cfg = dict(pspec["config"])
            if pspec["model_id"] == "DL03":
                cfg["n_epochs"] = 10
            py_exe = REPO_ROOT / pspec["env_name"] / "Scripts" / "python.exe"
            art_p = tmp / f"{pid}.pkl"
            tw_p = tmp / f"{pid}_tw.json"
            iw_p = tmp / f"{pid}_iw.json"
            tr_spec = tmp / f"{pid}_tr.json"
            tr_spec.write_text(json.dumps({
                "run_id": "SYN_READINESS", "pipeline_id": pid, "model_id": pspec["model_id"], "fold_id": 0, "attempt_id": "attempt_001",
                "representation": pspec["representation"], "augmentation": pspec["augmentation"],
                "epochs": cfg.get("n_epochs"), "config": cfg, "config_sha256": pspec["config_sha256"],
                "train_npz_path": str(syn_tr_npz), "synthetic_probe_npz_path": str(probe_npz),
                "expected_fit_pop_hash": array_sha256(X_syn_tr), "expected_fit_y_hash": array_sha256(y_syn_tr),
                "expected_probe_hash": probe_reg["probe_array_sha256"],
                "artifact_path": str(art_p), "train_worker_json": str(tw_p),
            }))
            tr_res = run_monitored_subprocess(
                [str(py_exe), str(REPO_ROOT / "scripts" / "run_m08ac_training_worker.py"), "--spec-json", str(tr_spec)],
                cwd=REPO_ROOT, timeout_sec=600, monitor_gpu=(pspec["backend"] == "cuda:0"),
            )
            tw_data = json.loads(tw_p.read_text())
            inf_spec = tmp / f"{pid}_inf.json"
            inf_spec.write_text(json.dumps({
                "run_id": "SYN_READINESS", "pipeline_id": pid, "model_id": pspec["model_id"], "fold_id": 0, "attempt_id": "attempt_001",
                "representation": pspec["representation"], "artifact_path": str(art_p),
                "expected_artifact_sha256": tw_data["artifact_sha256"],
                "synthetic_probe_npz_path": str(probe_npz), "expected_probe_hash": probe_reg["probe_array_sha256"],
                "y_probe_orig": tw_data["y_probe_orig"], "reload_probe_csv": str(tmp / f"{pid}_probe.csv"),
                "label_free_eval_inputs": [{"condition_id": "CLEAN", "npz_path": str(syn_lf_npz), "array_sha256": array_sha256(X_syn_val), "source_row_id_sha256": array_sha256(syn_ids)}],
                "raw_predictions_csv": str(tmp / f"{pid}_raw.csv.gz"), "inf_worker_json": str(iw_p),
            }))
            inf_res = run_monitored_subprocess(
                [str(py_exe), str(REPO_ROOT / "scripts" / "run_m08ac_inference_worker.py"), "--spec-json", str(inf_spec)],
                cwd=REPO_ROOT, timeout_sec=600, monitor_gpu=(pspec["backend"] == "cuda:0"),
            )
            probe_df = pd.read_csv(tmp / f"{pid}_probe.csv", float_precision="round_trip")
            max_diff = float(np.abs(probe_df["y_probe_orig"] - probe_df["y_probe_reload"]).max())
            proj_attempt_sec = (tr_res["elapsed_sec"] / scale) + (inf_res["elapsed_sec"] * 17.0)
            readiness_rows.append({
                "pipeline_id": pid,
                "train_rc": tr_res["returncode"],
                "inf_rc": inf_res["returncode"],
                "reload_max_diff_um": max_diff,
                "measured_train_sec": round(tr_res["elapsed_sec"], 2),
                "measured_1cond_inf_sec": round(inf_res["elapsed_sec"], 2),
                "projected_full_attempt_sec": round(proj_attempt_sec, 2),
                "peak_rss_gib": round(max(tr_res.get("peak_rss_bytes") or 0, inf_res.get("peak_rss_bytes") or 0) / (1024 ** 3), 3),
                "ready": tr_res["returncode"] == 0 and inf_res["returncode"] == 0 and max_diff <= 1e-5 and proj_attempt_sec <= 1800.0,
            })

    r_df = pd.DataFrame(readiness_rows)
    r_df.to_csv(run_dir / "synthetic_readiness" / "M08AC_SYNTHETIC_READINESS_RESULTS.csv", index=False)
    # Project total across 15 attempts (12 ML01 + 3 DL03)
    ml01_rp05_t = float(r_df.loc[r_df["pipeline_id"] == "ML01__RP05__AU03", "projected_full_attempt_sec"].iloc[0])
    ml01_rp02_t = float(r_df.loc[r_df["pipeline_id"] == "ML01__RP02__AU04", "projected_full_attempt_sec"].iloc[0])
    dl03_rp05_t = float(r_df.loc[r_df["pipeline_id"] == "DL03__RP05__AU03", "projected_full_attempt_sec"].iloc[0])
    total_proj_sec = 9.0 * ml01_rp05_t + 3.0 * ml01_rp02_t + 3.0 * dl03_rp05_t

    (run_dir / "resource_feasibility" / "M08AC_RESOURCE_FEASIBILITY_REPORT.md").write_text(
        f"# M08A-C Resource Feasibility Report\n\n"
        f"- `ML01__RP02` projected attempt: `{ml01_rp02_t:.1f} s`\n"
        f"- `ML01__RP05` projected attempt: `{ml01_rp05_t:.1f} s`\n"
        f"- `DL03__RP05` projected attempt (extrapolated 10->140 ep): `{dl03_rp05_t:.1f} s`\n"
        f"- **Total projected 15-attempt cumulative time:** `{total_proj_sec:.1f} s` vs `10,800.0 s` ceiling (`feasible={total_proj_sec <= 10800.0}`)\n",
        encoding="utf-8",
    )

    # 4. Generate 9 new fold-local AU01-AU03 matrices (namespace=80023) & verify AU04 + 51 eval matrices + label-free inputs
    aug_dir = run_dir / "augmentation"
    aug_dir.mkdir(parents=True, exist_ok=True)
    new_aug_rows = []
    aug_diag_rows = []
    au04_rows = []

    m08a_aug_reg = yaml.safe_load((p_m08a / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml").read_text(encoding="utf-8"))
    for fid in [0, 1, 2]:
        clean_npz = p_m08a / "data_prep" / "folds" / f"fold_{fid}_train_clean.npz"
        cd = np.load(clean_npz)
        X_clean = np.ascontiguousarray(cd["X_tr_clean"], dtype=np.float32)
        y_clean = np.ascontiguousarray(cd["y_tr_clean"], dtype=np.float64)
        ids_clean = np.ascontiguousarray(cd["source_row_id"], dtype=np.int64)

        for pol in ["AU01", "AU02", "AU03"]:
            X_aug, params_df = generate_m08a_augmented_profiles(X_clean, fold_id=fid, policy_code=pol)
            X_full = np.ascontiguousarray(np.vstack([X_clean, X_aug]), dtype=np.float32)
            y_full = np.ascontiguousarray(np.concatenate([y_clean, y_clean]), dtype=np.float64)
            ids_full = np.ascontiguousarray(np.concatenate([ids_clean, ids_clean]), dtype=np.int64)

            exp_p = aug_dir / f"fold_{fid}_train_{pol}.npz"
            np.savez(exp_p, X_tr_aug_only=X_aug, X_tr_full=X_full, y_tr_full=y_full, source_row_id=ids_full)
            new_aug_rows.append({
                "policy_code": pol, "fold_id": fid, "namespace": M08A_AUG_NAMESPACE, "base_seed": BASE_SEED,
                "n_clean_rows": int(len(X_clean)), "n_aug_only_rows": int(len(X_aug)), "n_total_2x_rows": int(len(X_full)),
                "aug_only_array_sha256": array_sha256(X_aug),
                "full_2x_array_sha256": array_sha256(X_full),
                "y_2x_sha256": array_sha256(y_full),
                "expanded_npz_path": str(exp_p),
            })
            aug_diag_rows.append({
                "policy_code": pol, "fold_id": fid,
                "preclip_below_0_total": int(params_df["preclip_below_0_count"].sum()),
                "preclip_above_255_total": int(params_df["preclip_above_255_count"].sum()),
                "a_min": float(params_df["a_contrast"].min()), "a_max": float(params_df["a_contrast"].max()),
                "b_min": float(params_df["b_brightness"].min()), "b_max": float(params_df["b_brightness"].max()),
                "sigma_min": float(params_df["sigma_noise"].min()), "sigma_max": float(params_df["sigma_noise"].max()),
            })

        # Verify existing AU04
        au04_p = p_m08a / "data_prep" / "folds" / f"fold_{fid}_train_AU04.npz"
        ad = np.load(au04_p)
        reg_entry = next(r for r in m08a_aug_reg["folds"] if int(r["fold"]) == fid)
        assert array_sha256(ad["X_tr_full"]) == reg_entry["full_2x_array_sha256"]
        assert array_sha256(ad["y_tr_full"]) == reg_entry["y_2x_sha256"]
        au04_rows.append({
            "fold_id": fid, "npz_path": str(au04_p),
            "n_total_2x_rows": int(len(ad["X_tr_full"])),
            "full_2x_array_sha256": reg_entry["full_2x_array_sha256"],
            "y_2x_sha256": reg_entry["y_2x_sha256"],
            "verified": True,
        })

    (run_dir / "data_identity" / "M08AC_NEW_AUGMENTATION_FINGERPRINTS.yaml").write_text(
        yaml.safe_dump({"realizations": new_aug_rows}, sort_keys=False), encoding="utf-8"
    )
    pd.DataFrame(new_aug_rows).to_csv(run_dir / "data_identity" / "M08AC_NEW_AUGMENTATION_FINGERPRINTS.csv", index=False)
    pd.DataFrame(aug_diag_rows).to_csv(run_dir / "data_identity" / "M08AC_AUGMENTATION_DIAGNOSTICS.csv", index=False)
    pd.DataFrame(au04_rows).to_csv(run_dir / "data_identity" / "M08AC_AU04_REUSE_VERIFICATION.csv", index=False)

    # Verify 51 canonical eval matrices & create label-free derivative containers
    eval_reg = pd.read_csv(p_m08a / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv")
    lf_dir = run_dir / "worker_inputs" / "eval_label_free"
    lf_dir.mkdir(parents=True, exist_ok=True)
    reuse_rows = []
    lf_rows = []
    for _, er in eval_reg.iterrows():
        orig_p = p_m08a / er["npz_path"]
        ed = np.load(orig_p)
        xv = ed["X_val"]
        ids = ed["source_row_id"]
        assert array_sha256(xv) == er["array_sha256"]
        assert array_sha256(ids) == er["source_row_id_sha256"]
        lf_p = lf_dir / orig_p.name
        np.savez(lf_p, X_val=xv, source_row_id=ids)
        reuse_rows.append({**er.to_dict(), "original_npz_abs_path": str(orig_p), "verified": True})
        lf_rows.append({
            "fold_id": int(er["fold"]), "condition_id": er["condition_id"],
            "label_free_npz_path": str(lf_p), "array_sha256": er["array_sha256"],
            "source_row_id_sha256": er["source_row_id_sha256"],
            "contains_labels": False,
        })
    pd.DataFrame(reuse_rows).to_csv(run_dir / "data_identity" / "M08AC_CANONICAL_EVALUATION_REUSE_REGISTER.csv", index=False)
    pd.DataFrame(lf_rows).to_csv(run_dir / "data_identity" / "M08AC_LABEL_FREE_INPUT_IDENTITY_REGISTER.csv", index=False)

    start_ok = bool(r_df["ready"].all()) and (total_proj_sec <= 10800.0) and (len(new_aug_rows) == 9) and (len(lf_rows) == 51)
    (run_dir / "corrective_preflight" / "M08AC_SCIENTIFIC_START_GATE.json").write_text(
        json.dumps({
            "start_gate_passed": start_ok,
            "all_synthetic_ready": bool(r_df["ready"].all()),
            "total_projected_sec": round(total_proj_sec, 2),
            "cumulative_cap_sec": 10800.0,
            "new_augmentations_verified": len(new_aug_rows),
            "au04_reused_verified": len(au04_rows),
            "label_free_eval_inputs_verified": len(lf_rows),
        }, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"start_gate_passed": start_ok, "total_proj_sec": round(total_proj_sec, 2), "readiness": readiness_rows}, indent=2))


if __name__ == "__main__":
    main()
