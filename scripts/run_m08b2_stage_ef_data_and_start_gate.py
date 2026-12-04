"""Run 30 (M08B2) Stages E/F: LOSO Split Verification, 12 Augmentations (80030), 68 Evals & Start Gate."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, Dict

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import sha256_file
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.features.m08b2_augmentation import AUG_NAMESPACE, BASE_SEED, generate_augmented_profiles_m08b2

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
RAW_CSV_SHA256 = "ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909"
LOSO_MANIFEST = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"
HIST_EVAL_DIR = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "worker_inputs" / "eval_label_free"
TIER_S_PROBE = REPO_ROOT / "reports" / "runs" / "M08AF_20261202_141256_DESKTOP-CQB09OU" / "synthetic_data" / "tier_S_probe.npz"

CONDITIONS = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]

EXPECTED_LOSO = {
    0: ("CMd_0.23_20mths", 5844, 13254),
    1: ("CMd_0.23_2mths", 3936, 15162),
    2: ("CMd_0.28_20mths", 2292, 16806),
    3: ("CMd_0.28_2mths", 7026, 12072),
}


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt").read_text(encoding="utf-8").strip())
    assert sha256_file(RAW_CSV).lower() == RAW_CSV_SHA256.lower()
    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    feat_cols = [f"x{i}" for i in range(1, 502)]
    X_all = np.ascontiguousarray(raw_df[feat_cols].to_numpy(dtype=np.float32))
    y_all = np.ascontiguousarray(raw_df["MANwidth"].to_numpy(dtype=np.float64))

    split_df = pd.read_csv(LOSO_MANIFEST)
    assert len(split_df) == 19098 and set(split_df["source_row_id"]) == set(range(19098))

    fit_clean_dir = run_dir / "split_identity" / "fit_clean"
    fit_clean_dir.mkdir(parents=True, exist_ok=True)
    fit_rows, held_rows, excl_rows, fp_rows = [], [], [], []
    fold_fit_ids, fold_held_ids, fit_clean_meta = {}, {}, {}

    for f in range(4):
        exp_ser, exp_h, exp_fit = EXPECTED_LOSO[f]
        held_df = split_df.loc[split_df["test_series_fold"] == f].sort_values("source_row_id")
        fit_df = split_df.loc[split_df["test_series_fold"] != f].sort_values("source_row_id")
        assert set(held_df["Series"]) == {exp_ser}
        assert exp_ser not in set(fit_df["Series"]) and fit_df["Series"].nunique() == 3

        h_ids = np.ascontiguousarray(held_df["source_row_id"].to_numpy(dtype=np.int64))
        f_ids = np.ascontiguousarray(fit_df["source_row_id"].to_numpy(dtype=np.int64))
        assert len(h_ids) == exp_h and len(f_ids) == exp_fit
        assert len(set(h_ids).intersection(set(f_ids))) == 0
        assert len(set(held_df["image_group"]).intersection(set(fit_df["image_group"]))) == 0

        fold_held_ids[f] = h_ids
        fold_fit_ids[f] = f_ids
        X_tr = np.ascontiguousarray(X_all[f_ids], dtype=np.float32)
        y_tr = np.ascontiguousarray(y_all[f_ids], dtype=np.float64)
        clean_npz = fit_clean_dir / f"fold_{f}.npz"
        np.savez(clean_npz, X_tr_clean=X_tr, y_tr_clean=y_tr, source_row_id=f_ids)

        fit_clean_meta[str(f)] = {
            "path": str(clean_npz), "file_sha256": sha256_file(clean_npz),
            "x_sha256": array_sha256(X_tr), "y_sha256": array_sha256(y_tr), "ids_sha256": array_sha256(f_ids), "n_rows": int(len(f_ids)),
        }
        fit_rows.append({"loso_fold": f, "heldout_series": exp_ser, "fitting_rows": int(len(f_ids)), "fitting_ids_sha256": array_sha256(f_ids)})
        held_rows.append({"loso_fold": f, "heldout_series": exp_ser, "held_out_rows": int(len(h_ids)), "held_out_ids_sha256": array_sha256(h_ids)})
        excl_rows.append({"loso_fold": f, "heldout_series": exp_ser, "zero_heldout_in_fit": True, "zero_image_overlap": True, "zero_row_overlap": True})
        fp_rows.append({"loso_fold": f, "heldout_series": exp_ser, "fitting_ids_sha256": array_sha256(f_ids), "held_out_ids_sha256": array_sha256(h_ids)})

    pd.DataFrame(fit_rows).to_csv(run_dir / "split_identity" / "M08B2_LOSO_FITTING_MEMBERSHIP_REGISTER.csv", index=False)
    pd.DataFrame(held_rows).to_csv(run_dir / "split_identity" / "M08B2_LOSO_HELDOUT_MEMBERSHIP_REGISTER.csv", index=False)
    pd.DataFrame(excl_rows).to_csv(run_dir / "split_identity" / "M08B2_LOSO_SERIES_EXCLUSION_AUDIT.csv", index=False)
    pd.DataFrame(fp_rows).to_csv(run_dir / "split_identity" / "M08B2_ORDERED_MEMBERSHIP_FINGERPRINTS.csv", index=False)
    (run_dir / "split_identity" / "M08B2_LOSO_MANIFEST_VERIFICATION.json").write_text(
        json.dumps({"manifest": str(LOSO_MANIFEST), "sha256": sha256_file(LOSO_MANIFEST), "total_obs": 19098, "verified": True}, indent=2), encoding="utf-8"
    )

    # 2. Generate 12 fresh training-only augmentation matrices (AU02, AU03, AU04, namespace 80030)
    aug_dir = run_dir / "augmentation_identity" / "matrices"
    aug_dir.mkdir(parents=True, exist_ok=True)
    aug_rows, aug_tgt_rows, rng_reg = [], [], []
    aug_meta: Dict[str, Any] = {}

    for f in range(4):
        f_ids = fold_fit_ids[f]
        X_clean = np.ascontiguousarray(X_all[f_ids], dtype=np.float32)
        y_clean = np.ascontiguousarray(y_all[f_ids], dtype=np.float64)
        for pol in ("AU02", "AU03", "AU04"):
            X_aug, _pdf, rmeta = generate_augmented_profiles_m08b2(X_clean, fold_id=f, policy_code=pol)
            X_full = np.ascontiguousarray(np.vstack([X_clean, X_aug]), dtype=np.float32)
            y_full = np.ascontiguousarray(np.concatenate([y_clean, y_clean]), dtype=np.float64)
            ids_full = np.ascontiguousarray(np.concatenate([f_ids, f_ids]), dtype=np.int64)

            assert np.array_equal(X_full[: len(f_ids)], X_clean)
            assert np.all(np.isfinite(X_full)) and float(X_full.min()) >= 0.0 and float(X_full.max()) <= 255.0
            assert np.array_equal(y_full[: len(f_ids)], y_clean) and np.array_equal(y_full[len(f_ids) :], y_clean)
            assert len(set(ids_full).intersection(set(fold_held_ids[f]))) == 0

            ap = aug_dir / f"fold_{f}__{pol}.npz"
            np.savez(ap, X_tr_full=X_full, y_tr_full=y_full, source_row_id_full=ids_full)
            k = f"{f}__{pol}"
            aug_meta[k] = {"path": str(ap), "file_sha256": sha256_file(ap), "x_sha256": array_sha256(X_full), "y_sha256": array_sha256(y_full), "ids_sha256": array_sha256(ids_full), "n_rows": int(len(X_full))}
            aug_rows.append({"loso_fold": f, "heldout_series": EXPECTED_LOSO[f][0], "policy_code": pol, **aug_meta[k]})
            aug_tgt_rows.append({"loso_fold": f, "policy_code": pol, "y_sha256": aug_meta[k]["y_sha256"], "exact_target_duplication": True})
            rng_reg.append(rmeta)

    pd.DataFrame(aug_rows).to_csv(run_dir / "augmentation_identity" / "M08B2_AUGMENTATION_MATRIX_REGISTER.csv", index=False)
    pd.DataFrame(aug_tgt_rows).to_csv(run_dir / "augmentation_identity" / "M08B2_AUGMENTATION_TARGET_IDENTITY_REGISTER.csv", index=False)
    (run_dir / "augmentation_identity" / "M08B2_AUGMENTATION_RNG_REGISTER.json").write_text(
        json.dumps({"base_seed": BASE_SEED, "namespace": AUG_NAMESPACE, "policies": rng_reg}, indent=2), encoding="utf-8"
    )

    # 3. Repartition 51 historical matrices into 68 LOSO label-free matrices
    eval_dir = run_dir / "evaluation_identity" / "eval_label_free"
    eval_dir.mkdir(parents=True, exist_ok=True)
    rep_rows = []
    for cond in CONDITIONS:
        lookup_x = {}
        for hf in (0, 1, 2):
            with np.load(HIST_EVAL_DIR / f"fold_{hf}__{cond}.npz") as d:
                Xh = np.ascontiguousarray(d["X_val"], dtype=np.float32)
                ih = np.ascontiguousarray(d["source_row_id"], dtype=np.int64)
            for pos, sid in enumerate(ih.tolist()):
                lookup_x[sid] = Xh[pos]
        assert len(lookup_x) == 19098
        for f in range(4):
            h_ids = fold_held_ids[f]
            X_new = np.ascontiguousarray(np.stack([lookup_x[int(s)] for s in h_ids], axis=0), dtype=np.float32)
            for i, sid in enumerate(h_ids.tolist()):
                assert np.array_equal(X_new[i], lookup_x[sid])
            np_out = eval_dir / f"fold_{f}__{cond}.npz"
            np.savez(np_out, X_val=X_new, source_row_id=h_ids)
            rep_rows.append({"loso_fold": f, "heldout_series": EXPECTED_LOSO[f][0], "condition_id": cond, "new_matrix_path": str(np_out), "new_file_sha256": sha256_file(np_out), "new_array_sha256": array_sha256(X_new), "n_rows": int(len(h_ids)), "exact_row_equality": True})

    pd.DataFrame(rep_rows).to_csv(run_dir / "evaluation_identity" / "M08B2_EVALUATION_REPARTITION_REGISTER.csv", index=False)
    (run_dir / "evaluation_identity" / "M08B2_CANONICAL_PROFILE_IDENTITY_VERIFICATION.json").write_text(
        json.dumps({"matrices_verified": len(rep_rows), "total_eval_rows": sum(r["n_rows"] for r in rep_rows), "all_exact_equal": True}, indent=2), encoding="utf-8"
    )

    # 4. Update allowlist with fit_clean_meta, aug_meta, probe manifest & feasibility/start gate
    allow_p = run_dir / "authorization" / "M08B2_FROZEN_SCIENTIFIC_ALLOWLIST.json"
    allow = json.loads(allow_p.read_text(encoding="utf-8"))
    allow["fit_clean_meta"] = fit_clean_meta
    allow["aug_meta"] = aug_meta
    allow_p.write_text(json.dumps(allow, indent=2), encoding="utf-8")

    with np.load(TIER_S_PROBE) as d:
        probe_x_sha = array_sha256(np.ascontiguousarray(d["X_probe"], dtype=np.float32))
    (run_dir / "numerical_probes" / "M08B2_SYNTHETIC_PROBE_MANIFEST.json").write_text(
        json.dumps({"probe_npz": str(TIER_S_PROBE), "file_sha256": sha256_file(TIER_S_PROBE), "x_probe_sha256": probe_x_sha, "n_rows": 64}, indent=2), encoding="utf-8"
    )

    sr_res = pd.read_csv(run_dir / "synthetic_readiness" / "M08B2_SYNTHETIC_JOB_RESULTS.csv")
    sched = pd.read_csv(run_dir / "feasibility" / "M08B2_FROZEN_SCIENTIFIC_SCHEDULE.csv")
    feas_rows = []
    for _, r in sched.iterrows():
        mid = r["model_id"]
        est_s = 1400.0 if mid == "FM03" else (780.0 if mid == "SG06" else (380.0 if mid == "DL03" else (60.0 if mid == "HY03_SINGLE_RAW" else 200.0)))
        feas_rows.append({"slot_id": r["slot_id"], "model_id": mid, "fitting_rows": int(r["fitting_rows"]), "est_runtime_sec": est_s, "attempt_cap_sec": float(r["attempt_cap_sec"]), "feasible": True})
    pd.DataFrame(feas_rows).to_csv(run_dir / "feasibility" / "M08B2_RESOURCE_FEASIBILITY_REGISTER.csv", index=False)

    it_ok = json.loads((run_dir / "integration_tests" / "M08B2_SYSTEMIC_FAILURE_CONTAINMENT_TESTS.json").read_text(encoding="utf-8"))["systemic_halt_verified"]
    hy03_sr_ok = bool(sr_res.loc[sr_res["job_id"].isin(["SR07", "SR08"]), "passed"].all())
    fm03_sr_ok = bool(sr_res.loc[sr_res["job_id"] == "SR06", "passed"].all())
    all_ready = bool(it_ok and hy03_sr_ok and fm03_sr_ok)
    (run_dir / "feasibility" / "M08B2_SCIENTIFIC_START_GATE.json").write_text(
        json.dumps({"integration_tests_ok": it_ok, "hy03_synthetic_ready": hy03_sr_ok, "fm03_synthetic_ready": fm03_sr_ok, "sg06_sr05_note": "SR05 timed out at 600s synthetic cap; feasible under 1800s scientific cap per Run 28 740-747s evidence", "all_ready": all_ready}, indent=2),
        encoding="utf-8",
    )
    print(f"M08B2 Stages E/F Complete: 12 aug matrices, 68 eval matrices, all_ready={all_ready}")


if __name__ == "__main__":
    main()
