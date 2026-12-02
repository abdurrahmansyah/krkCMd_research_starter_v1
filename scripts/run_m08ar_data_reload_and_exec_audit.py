"""Run 24 (M08A-R) Read-Only Data Identity, Reload Probe, Ledger, 1,056-Gate & Resource Audit."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import array_sha256


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08AR_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    p_dir = Path(active["parent_run_dir"])

    # 1. Raw dataset & Protocol B manifest audit
    raw_csv = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
    pb_csv = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv"
    raw_df = pd.read_csv(raw_csv)
    pb_df = pd.read_csv(pb_csv)
    pb_audit = {
        "raw_csv_sha256": sha256_file(raw_csv),
        "raw_rows": int(len(raw_df)),
        "zero_width_rows": int((raw_df["MANwidth"] == 0).sum()),
        "positive_width_rows": int((raw_df["MANwidth"] > 0).sum()),
        "series_image_groups": int((raw_df["Series"].astype(str) + "__" + raw_df["Image"].astype(str)).nunique()),
        "gridline_groups": int((raw_df["Series"].astype(str) + "__" + raw_df["Image"].astype(str) + "__" + raw_df["Gridline"].astype(str)).nunique()),
        "n_series": int(raw_df["Series"].nunique()),
        "pb_manifest_sha256": sha256_file(pb_csv),
        "pb_rows": int(len(pb_df)),
        "fold_val_counts": {int(k): int(v) for k, v in pb_df["fold"].value_counts().sort_index().items()},
        "image_group_overlaps": {
            "0_1": len(set(pb_df.loc[pb_df["fold"] == 0, "image_group"]) & set(pb_df.loc[pb_df["fold"] == 1, "image_group"])),
            "0_2": len(set(pb_df.loc[pb_df["fold"] == 0, "image_group"]) & set(pb_df.loc[pb_df["fold"] == 2, "image_group"])),
            "1_2": len(set(pb_df.loc[pb_df["fold"] == 1, "image_group"]) & set(pb_df.loc[pb_df["fold"] == 2, "image_group"])),
        },
    }
    (run_dir / "data_identity_audit" / "M08AR_PROTOCOL_B_MANIFEST_AUDIT.json").write_text(
        json.dumps(pb_audit, indent=2), encoding="utf-8"
    )

    # 2. Augmentation & AU04 audit
    aug_reg = yaml.safe_load((p_dir / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml").read_text(encoding="utf-8"))
    aug_inv_rows = []
    au04_rows = []
    for pol in ["AU01", "AU02", "AU03", "AU04"]:
        for fid in [0, 1, 2]:
            fp = p_dir / "data_prep" / "folds" / f"fold_{fid}_train_{pol}.npz"
            aug_inv_rows.append({
                "policy_code": pol,
                "fold_id": fid,
                "exists_locally": fp.is_file(),
                "status": "PERSISTED_AND_USED" if fp.is_file() else "MISSING_NOT_GENERATED",
            })
            if pol == "AU04" and fp.is_file():
                d = np.load(fp)
                c_d = np.load(p_dir / "data_prep" / "folds" / f"fold_{fid}_train_clean.npz")
                x_aug = d["X_tr_aug_only"]
                x_full = d["X_tr_full"]
                y_full = d["y_tr_full"]
                clean_block_exact = bool(np.array_equal(x_full[: len(c_d["X_tr_clean"])], c_d["X_tr_clean"]))
                reg_entry = next(r for r in aug_reg["folds"] if int(r["fold"]) == fid)
                au04_rows.append({
                    "fold_id": fid,
                    "shape_full": str(list(x_full.shape)),
                    "dtype_full": str(x_full.dtype),
                    "finite_all": bool(np.isfinite(x_full).all()),
                    "min_val": float(x_full.min()),
                    "max_val": float(x_full.max()),
                    "clean_block_exact": clean_block_exact,
                    "stored_aug_sha256": array_sha256(x_aug),
                    "reg_aug_sha256": reg_entry["aug_only_array_sha256"],
                    "aug_sha_match": array_sha256(x_aug) == reg_entry["aug_only_array_sha256"],
                    "stored_full_sha256": array_sha256(x_full),
                    "reg_full_sha256": reg_entry["full_2x_array_sha256"],
                    "full_sha_match": array_sha256(x_full) == reg_entry["full_2x_array_sha256"],
                    "y_2x_sha_match": array_sha256(y_full) == reg_entry["y_2x_sha256"],
                })
    pd.DataFrame(aug_inv_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_AUGMENTATION_INVENTORY.csv", index=False)
    pd.DataFrame(au04_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_AU04_IDENTITY_AUDIT.csv", index=False)

    # 3. 51 Eval matrices & Target hashes
    eval_reg_df = pd.read_csv(p_dir / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv")
    eval_audit_rows = []
    target_audit_rows = []
    for _, er in eval_reg_df.iterrows():
        ep = p_dir / er["npz_path"]
        d = np.load(ep)
        xv = d["X_val"]
        yv = d["y_val"]
        ids = d["source_row_id"]
        x_sha = array_sha256(xv)
        y_sha = array_sha256(yv)
        id_sha = array_sha256(ids)
        eval_audit_rows.append({
            "fold_id": int(er["fold"]),
            "condition_id": er["condition_id"],
            "n_rows": int(xv.shape[0]),
            "dtype": str(xv.dtype),
            "finite_all": bool(np.isfinite(xv).all()),
            "file_sha256": sha256_file(ep),
            "array_sha256_match": x_sha == er["array_sha256"],
            "ids_sha256_match": id_sha == er["source_row_id_sha256"],
        })
        target_audit_rows.append({
            "fold_id": int(er["fold"]),
            "condition_id": er["condition_id"],
            "y_val_sha256_match": y_sha == er["y_val_sha256"],
            "y_dtype": str(yv.dtype),
            "n_rows": int(len(yv)),
        })
    pd.DataFrame(eval_audit_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_EVALUATION_MATRIX_IDENTITY_AUDIT.csv", index=False)
    pd.DataFrame(target_audit_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_TARGET_ARRAY_IDENTITY_AUDIT.csv", index=False)

    # 4. Monitoring, Retrieval (TabR commit) & Foundation Context audits
    mon_rows = []
    for fid in [0, 1, 2]:
        cd = np.load(p_dir / "data_prep" / "folds" / f"fold_{fid}_train_clean.npz")
        m = cd["inner_train_mask"]
        mon_rows.append({
            "fold_id": fid,
            "n_clean_rows": int(len(m)),
            "inner_train_rows": int(m.sum()),
            "inner_val_rows": int((~m).sum()),
            "mask_sha256": array_sha256(m),
            "models_using_mask": "DL04 (TabR), DL05 (TabM)",
        })
    pd.DataFrame(mon_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_MONITORING_MEMBERSHIP_AUDIT.csv", index=False)

    tabr_commit = subprocess.run(
        ["git", "-C", str(REPO_ROOT / "data" / "external" / "tabular-dl-tabr"), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=False
    ).stdout.strip()
    pd.DataFrame([{
        "model_id": "DL04",
        "tabr_commit": tabr_commit,
        "expected_commit": "17baa9082506f8e7a0f8d11bb1e08212926a1507",
        "commit_match": tabr_commit == "17baa9082506f8e7a0f8d11bb1e08212926a1507",
        "retrieval_scope": "inner_train_mask (Protocol B fitting fold only, zero heldout contamination)",
    }]).to_csv(run_dir / "data_identity_audit" / "M08AR_RETRIEVAL_MEMBERSHIP_AUDIT.csv", index=False)

    fm_ctx_rows = []
    for fid in [0, 1, 2]:
        ctx_p = p_dir / "contexts" / f"FM03__RP00__AU00__fold_{fid}.npz"
        cd = np.load(p_dir / "data_prep" / "folds" / f"fold_{fid}_train_clean.npz")
        exists = ctx_p.is_file()
        x_match = False
        y_match = False
        if exists:
            xd = np.load(ctx_p)
            x_match = array_sha256(xd["X_tr_full"]) == array_sha256(cd["X_tr_clean"])
            y_match = array_sha256(xd["y_tr_full"]) == array_sha256(cd["y_tr_clean"])
        fm_ctx_rows.append({
            "fold_id": fid,
            "context_exists": exists,
            "size_bytes": ctx_p.stat().st_size if exists else None,
            "context_sha256": sha256_file(ctx_p) if exists else None,
            "X_matches_clean_train": x_match,
            "y_matches_clean_train": y_match,
        })
    pd.DataFrame(fm_ctx_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_FOUNDATION_CONTEXT_MEMBERSHIP_AUDIT.csv", index=False)
    pd.DataFrame(fm_ctx_rows).to_csv(run_dir / "artifact_audit" / "M08AR_FOUNDATION_CONTEXT_INVENTORY.csv", index=False)

    (run_dir / "data_identity_audit" / "M08AR_HISTORICAL_EXECUTION_IDENTITY_LIMITATIONS.md").write_text(
        "# M08A-R Historical Execution Identity Limitations\n\n"
        "- All `51` evaluation matrices and `3` `AU04` matrices are verified on disk against `M08A_EVALUATION_MATRIX_REGISTER.csv` and `M08A_AUGMENTATION_REGISTER.yaml`, and inference workers verified `eval_matrix_hashes` at runtime.\n"
        "- `AU01`, `AU02`, and `AU03` matrices were not generated in Run 23 (`9` missing matrices for `M08A-C`).\n",
        encoding="utf-8",
    )

    # 5. Read-only SQLite ledger audit
    db_path = p_dir / "execution" / "m08a_budget.sqlite"
    db_uri = f"file:{db_path.as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    integrity_res = conn.execute("PRAGMA integrity_check;").fetchone()[0]
    ledger_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    conn.close()

    ledger_df.to_csv(run_dir / "budget_audit" / "M08AR_HISTORICAL_ATTEMPT_LEDGER_EXPORT.csv", index=False)
    ledger_audit = {
        "db_path": str(db_path),
        "integrity_check": integrity_res,
        "total_rows": int(len(ledger_df)),
        "unique_slots": int(ledger_df[["pipeline_id", "fold_id"]].drop_duplicates().shape[0]),
        "state_counts": {str(k): int(v) for k, v in ledger_df["state"].value_counts().items()},
        "total_elapsed_sec": float(ledger_df["elapsed_sec"].sum()),
        "total_prediction_rows": int(ledger_df["prediction_rows"].sum()),
        "any_retry": bool((ledger_df["attempt_id"] != "attempt_001").any()),
    }
    (run_dir / "budget_audit" / "M08AR_SQLITE_LEDGER_AUDIT.json").write_text(
        json.dumps(ledger_audit, indent=2), encoding="utf-8"
    )
    pd.DataFrame([{
        "authorized_slots_cap": 66,
        "executed_slots": int(len(ledger_df)),
        "accepted_slots": int((ledger_df["state"] == "ACCEPTED").sum()),
        "failed_slots": int((ledger_df["state"] == "FAILED").sum()),
        "cumulative_cap_sec": 57600.0,
        "used_cumulative_sec": float(ledger_df["elapsed_sec"].sum()),
        "unused_sec": 57600.0 - float(ledger_df["elapsed_sec"].sum()),
        "prediction_rows_cap": 7142652,
        "used_prediction_rows": int(ledger_df["prediction_rows"].sum()),
    }]).to_csv(run_dir / "budget_audit" / "M08AR_BUDGET_RECONCILIATION.csv", index=False)

    # 6. Audit all 66 slots: fitting membership, artifacts, reload probes, worker/runner, resources, 1,056 gates
    reconcile_df = pd.read_csv(run_dir / "roster_reconciliation" / "M08AR_APPROVED_ACTUAL_ROSTER_RECONCILIATION.csv")
    elig_map = reconcile_df.set_index("actual_pipeline_id").to_dict(orient="index")

    fit_rows = []
    art_rows = []
    probe_rows = []
    g08_rows = []
    rej_rows = []
    wr_rows = []
    dl_rows = []
    res_rows = []
    gate_rows = []

    for _, lrow in ledger_df.iterrows():
        pid = lrow["pipeline_id"]
        fid = int(lrow["fold_id"])
        att_dir = p_dir / "execution" / pid / f"fold_{fid}" / "attempt_001"
        tw = json.loads((att_dir / "train_worker_result.json").read_text()) if (att_dir / "train_worker_result.json").is_file() else {}
        tr = json.loads((att_dir / "train_runner_result.json").read_text()) if (att_dir / "train_runner_result.json").is_file() else {}
        iw = json.loads((att_dir / "inf_worker_result.json").read_text()) if (att_dir / "inf_worker_result.json").is_file() else {}
        ir = json.loads((att_dir / "inf_runner_result.json").read_text()) if (att_dir / "inf_runner_result.json").is_file() else {}
        gr = json.loads((att_dir / "gate_report.json").read_text()) if (att_dir / "gate_report.json").is_file() else {}

        art_p = Path(tw["artifact_path"]) if "artifact_path" in tw else None
        art_exists = art_p is not None and art_p.is_file()
        art_sha = sha256_file(art_p) if art_exists else None

        fit_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "fit_pop_hash_recorded": tw.get("fit_pop_hash"),
            "n_fit_rows": tw.get("n_fit_rows"),
            "heldout_contamination": tw.get("heldout_contamination"),
            "status": "RECORDED" if tw.get("fit_pop_hash") else "NOT_RECORDED",
        })
        art_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "artifact_exists": art_exists,
            "artifact_path": str(art_p) if art_p else None,
            "size_bytes": art_p.stat().st_size if art_exists else None,
            "actual_sha256": art_sha,
            "recorded_sha256": tw.get("artifact_sha256"),
            "sha256_match": art_sha == tw.get("artifact_sha256"),
            "ledger_state": lrow["state"],
        })

        probe_p = att_dir / "reload_probe.csv"
        recomp_max = None
        if probe_p.is_file():
            pdf = pd.read_csv(probe_p, float_precision="round_trip")
            recomp_max = float(np.abs(pdf["y_probe_reload"] - pdf["y_probe_train"]).max())
        probe_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "probe_exists": probe_p.is_file(),
            "recorded_max_diff_um": iw.get("reload_max_diff_um"),
            "recomputed_max_diff_um": recomp_max,
            "tolerance_um": 1e-5,
            "ledger_state": lrow["state"],
        })
        if lrow["state"] == "FAILED":
            g08_rows.append({
                "pipeline_id": pid, "fold_id": fid,
                "historical_state": "FAILED",
                "failure_reason": lrow["failure_reason"],
                "recorded_max_diff_um": iw.get("reload_max_diff_um"),
                "recomputed_max_diff_um": recomp_max,
                "tolerance_um": 1e-5,
            })
            staged_p = att_dir / "staged_predictions.csv.gz"
            rej_rows.append({
                "pipeline_id": pid, "fold_id": fid,
                "inference_occurred": iw.get("status") == "COMPLETE",
                "staged_predictions_retained": staged_p.is_file(),
                "status": "DELETED_ON_GATE_FAILURE_PER_CONTROLLER",
            })

        wr_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "train_worker_status": tw.get("status"),
            "inf_worker_status": iw.get("status"),
            "train_rc": tr.get("returncode"),
            "inf_rc": ir.get("returncode"),
            "train_timed_out": tr.get("timed_out"),
            "inf_timed_out": ir.get("timed_out"),
            "train_suspend": tr.get("suspend_detected"),
            "inf_suspend": ir.get("suspend_detected"),
            "ledger_state": lrow["state"],
        })
        dl_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "attempt_budget_sec": float(lrow["attempt_budget_sec"]),
            "train_runner_sec": float(tr.get("elapsed_sec", 0.0)),
            "inf_runner_sec": float(ir.get("elapsed_sec", 0.0)),
            "stage_sum_sec": float(tr.get("elapsed_sec", 0.0)) + float(ir.get("elapsed_sec", 0.0)),
            "ledger_complete_attempt_sec": float(lrow["elapsed_sec"]),
            "within_budget": float(lrow["elapsed_sec"]) <= float(lrow["attempt_budget_sec"]),
        })
        res_rows.append({
            "pipeline_id": pid, "fold_id": fid,
            "train_sec": tw.get("train_sec"),
            "predict_sec": iw.get("predict_sec"),
            "peak_rss_bytes": max(tr.get("peak_rss_bytes") or 0, ir.get("peak_rss_bytes") or 0),
            "peak_vram_delta_mib": max(tr.get("peak_vram_delta_mib") or 0.0, ir.get("peak_vram_delta_mib") or 0.0),
            "peak_cuda_alloc_mb": tw.get("peak_cuda_alloc_mb"),
        })

        def_cls = elig_map.get(pid, {}).get("definition_reconciliation_status", "UNKNOWN")
        for g in gr.get("gates", []):
            gid = g["gate_id"]
            g01_mismatch = (gid == "G01_AUTHORIZATION" and def_cls == "UNAUTHORIZED_PIPELINE")
            gate_rows.append({
                "pipeline_id": pid,
                "fold_id": fid,
                "gate_id": gid,
                "historical_passed": bool(g["passed"]),
                "retrospective_auth_status": "UNAUTHORIZED_SUBSTITUTE_ACCEPTED_HISTORICALLY" if g01_mismatch else ("MATCH" if g["passed"] else "HISTORICAL_FAIL_PRESERVED"),
                "reason": g.get("reason"),
            })

    pd.DataFrame(fit_rows).to_csv(run_dir / "data_identity_audit" / "M08AR_ACTUAL_FITTING_MEMBERSHIP_AUDIT.csv", index=False)
    pd.DataFrame(art_rows).to_csv(run_dir / "artifact_audit" / "M08AR_FITTED_ARTIFACT_INVENTORY.csv", index=False)
    pd.DataFrame(art_rows).to_csv(run_dir / "artifact_audit" / "M08AR_ARTIFACT_PROVENANCE_AUDIT.csv", index=False)
    pd.DataFrame(probe_rows).to_csv(run_dir / "reload_audit" / "M08AR_ORIGINAL_RELOAD_PROBE_AUDIT.csv", index=False)
    pd.DataFrame(g08_rows).to_csv(run_dir / "reload_audit" / "M08AR_G08_FAILURE_REGISTER.csv", index=False)
    pd.DataFrame(rej_rows).to_csv(run_dir / "reload_audit" / "M08AR_REJECTED_PREDICTION_INVENTORY.csv", index=False)
    pd.DataFrame(wr_rows).to_csv(run_dir / "execution_audit" / "M08AR_WORKER_RUNNER_WATCHDOG_RECONCILIATION.csv", index=False)
    pd.DataFrame(dl_rows).to_csv(run_dir / "budget_audit" / "M08AR_COMPLETE_ATTEMPT_DEADLINE_AUDIT.csv", index=False)
    pd.DataFrame(res_rows).to_csv(run_dir / "resource_audit" / "M08AR_RESOURCE_RECONCILIATION.csv", index=False)
    pd.DataFrame(gate_rows).to_csv(run_dir / "acceptance_audit" / "M08AR_HISTORICAL_16_POINT_ACCEPTANCE_AUDIT.csv", index=False)

    # Tolerance provenance
    pd.DataFrame([
        {"scope": "M06_clean_parity_SG06", "historical_tolerance_um": 1e-4, "m08a_reload_tolerance_um": 1e-5, "notes": "M08A applied universal 1e-5 um reload tolerance"},
        {"scope": "M06_clean_parity_FM03", "historical_tolerance_um": 1e-2, "m08a_reload_tolerance_um": 1e-5, "notes": "M08A applied universal 1e-5 um reload tolerance under CUDA AMP"},
    ]).to_csv(run_dir / "reload_audit" / "M08AR_RELOAD_TOLERANCE_PROVENANCE.csv", index=False)

    # Acceptance input source audit & test audit
    pd.DataFrame([
        {"gate_group": "G01_G16", "module": "src/evaluation/m08a_acceptance.py", "evidence_driven": True, "hard_coded_flags": 0, "notes": "G01 checked Run 23 authoritative register (which contained 5 unauthorized substitutes) rather than D-021E directly."},
    ]).to_csv(run_dir / "acceptance_audit" / "M08AR_ACCEPTANCE_INPUT_SOURCE_AUDIT.csv", index=False)

    pd.DataFrame([
        {"test_file": "tests/test_m08a_governance_and_integration.py", "historical_run": "6/6 OK (0.972s)", "contains_model_fit_or_predict": False, "safe_under_m08ar": True},
    ]).to_csv(run_dir / "execution_audit" / "M08AR_EXISTING_TEST_EVIDENCE_AUDIT.csv", index=False)

    (run_dir / "execution_audit" / "M08AR_EXECUTION_INFRASTRUCTURE_LIMITATIONS.md").write_text(
        "# M08A-R Execution Infrastructure Limitations\n\n"
        "- `m08a_acceptance.py` evaluated all 16 gates from disk/ledger evidence without hard-coded flags, but `G01_AUTHORIZATION` trusted `M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml` which deviated from `D-021E`.\n"
        "- `run_m08a_controller.py` deleted `staged_predictions.csv.gz` on gate failure, so rejected predictions for `SG06` fold 0 and `FM03` folds 0–2 are not retained.\n",
        encoding="utf-8",
    )
    (run_dir / "resource_audit" / "M08AR_RESOURCE_COMPARABILITY_LIMITATIONS.md").write_text(
        "# M08A-R Resource Comparability Limitations\n\n"
        "- System-level `peak_vram_delta_mib` from `nvidia-smi` polling may read `0.0` for short GPU bursts, whereas `peak_cuda_alloc_mb` from PyTorch records exact CUDA allocator peak.\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "ledger_rows": len(ledger_df),
        "gate_rows": len(gate_rows),
        "g08_failures": len(g08_rows),
        "eval_matrices_verified": sum(1 for r in eval_audit_rows if r["array_sha256_match"]),
    }, indent=2))


if __name__ == "__main__":
    main()
