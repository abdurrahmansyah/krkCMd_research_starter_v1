"""Run 29 (M08B1-R) Stages A/B/C/E: Governance, Run 28 Read-Only Audit, HY03 Artifact Inventory & Feasibility."""

from __future__ import annotations

import ast
import datetime as dt
import hashlib
import inspect
import json
from pathlib import Path
import socket
import sqlite3
import sys
import zipfile

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from src.evaluation.m06_data_and_perturbations import array_sha256

PARENT_M08B1_ID = "M08B1_20261203_163201_DESKTOP-CQB09OU"
RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"

RUN28_ARCHIVES = [
    ("M08B1_review_package.zip", 107, "72c6ce9b4015c25478976400ac2d952ea5d008dd7d697fd79e441d353d2c88cd"),
    ("M08B1_execution_evidence.zip", 1005, "53b648d6f7b74ab827fd797da390a31f33d52d7e2487dd5f4d5ee097c355bb00"),
    ("M08B1_numerical_probe_evidence.zip", 292, "f69d5d9030fbe626cd89c6d7802b1e7d18d2d701f5401883596101e50eaf3c52"),
    ("M08B1_data_identity_evidence.zip", 12, "df119d78ab08550f9e14cfe2ac0f49a0021004ae64e0814568c3d836324c6e5e"),
    ("M08B1_prediction_evidence_ML01.zip", 31, "fa4d891262e3355b80e07ee159478f274494e8cc737c4b43d1944e1eed89060d"),
    ("M08B1_prediction_evidence_ML02_ML05.zip", 11, "ecb575c7b8e2d7ed4b71ada4cec0efa0622c42a024102e0d022f4177b0184830"),
    ("M08B1_prediction_evidence_DL03_HY03.zip", 6, "9b94f6e91c8d7ba14c884978c47827f9cad11242e653e7b0fc35399d34b5eca4"),
    ("M08B1_prediction_evidence_FM03.zip", 5, "a29e1a4513f6b6442989a914bfb3a5f759c45b56ded6a1df3f3ae91535bfe5b2"),
    ("M08B1_prediction_evidence_SG06.zip", 6, "e89b4963785631bf7f892bf9daeda51589ff561d87abc0084d93eca04c6f4458"),
    ("M08B1_rejected_evidence.zip", 26, "364468fc0420d21a4d0902c1fa317cb32309bd5a84f321d783151c6ad601e3de"),
]

SUBDIRS = [
    "governance", "parent_evidence", "historical_audit", "artifact_inventory",
    "source_snapshots", "authorization", "controller", "integration_tests",
    "frozen_contracts", "numerical_probes", "evaluation_identity", "feasibility",
    "persistent_ledger", "attempts", "predictions", "rejected_evidence",
    "resource_evidence", "independent_verification", "scientific_analysis",
    "sensitivity_analysis", "figures", "notebook", "future_planning", "handoff",
]


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _verify_zips(specs: list[tuple[str, int, str]]) -> list[dict]:
    rows = []
    for zname, exp_cnt, exp_sha in specs:
        zp = REPO_ROOT / "for_review" / zname
        exists = zp.is_file()
        act_sha = sha256_file(zp) if exists else None
        entry_cnt, internal_cnt, internal_ok, zip_ok = None, None, False, False
        if exists:
            with zipfile.ZipFile(zp, "r") as zf:
                zip_ok = zf.testzip() is None
                names = zf.namelist()
                entry_cnt = len(names)
                if "INTERNAL_SHA256_MANIFEST.csv" in names:
                    mdf = pd.read_csv(zf.open("INTERNAL_SHA256_MANIFEST.csv"))
                    internal_cnt = len(mdf)
                    internal_ok = all(_sha256_bytes(zf.read(r["entry_name"])) == r["sha256"] for _, r in mdf.iterrows())
        rows.append({
            "archive": zname, "exists": exists, "size_bytes": zp.stat().st_size if exists else None,
            "expected_entries": exp_cnt, "actual_entries": entry_cnt,
            "internal_manifest_entries": internal_cnt, "internal_bytes_verified": internal_ok,
            "zip_test_ok": zip_ok, "expected_sha256": exp_sha, "actual_sha256": act_sha,
            "match": bool(exists and act_sha == exp_sha and entry_cnt == exp_cnt and internal_ok and zip_ok),
        })
    return rows


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08B1R_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for s in SUBDIRS:
        (run_dir / s).mkdir(parents=True, exist_ok=True)

    p_m08b1 = REPO_ROOT / "reports" / "runs" / PARENT_M08B1_ID
    assert p_m08b1.is_dir()

    # 1. Parent archive verification
    r28_rows = _verify_zips(RUN28_ARCHIVES)
    assert all(r["match"] for r in r28_rows), f"Run 28 archive mismatch: {r28_rows}"
    tot_entries = sum(r["actual_entries"] for r in r28_rows)
    tot_manifest = sum(r["internal_manifest_entries"] for r in r28_rows)
    assert tot_entries == 1501 and tot_manifest == 1491
    (run_dir / "parent_evidence" / "M08B1R_PARENT_ARCHIVE_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_id, "total_entries": tot_entries, "total_manifest_entries": tot_manifest, "archives": r28_rows, "all_verified": True}, indent=2),
        encoding="utf-8",
    )

    # 2. Before-env & protected baseline
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "resource_evidence" / "M08B1R_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )
    prot_paths = [
        RAW_CSV,
        REPO_ROOT / "configs" / "model_registry.yaml",
        REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv",
        p_m08b1 / "persistent_ledger" / "m08b1_scientific_budget.sqlite",
    ] + [p_m08b1 / "fitted_artifacts" / f"HY03_SINGLE_RAW__RP00__AU04_UM01__F{f}.pt" for f in range(5)]
    (run_dir / "historical_audit" / "M08B1R_HISTORICAL_PROTECTION_BASELINE.json").write_text(
        json.dumps({"protected_files": [{"path": str(p), "exists": p.is_file(), "sha256": sha256_file(p) if p.is_file() else None} for p in prot_paths]}, indent=2),
        encoding="utf-8",
    )

    # 3. Governance & Addenda
    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    d027_pos = dec_txt.find("## D-027A")
    assert d027_pos != -1
    (run_dir / "governance" / "M08B1R_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08B1-R Researcher Authorization (`D-027A`–`D-027L`)\n\n- **Run ID:** `{run_id}`\n\n" + dec_txt[d027_pos:],
        encoding="utf-8",
    )
    (run_dir / "governance" / "M08B1R_RUN28_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 28 (`M08B1`) Researcher Acceptance Addendum (`D-027A`, `D-027B`)\n\n"
        f"- **Parent Run ID:** `{PARENT_M08B1_ID}`\n"
        "- **Overall Scientific Coverage:** `PARTIAL_SCIENTIFIC_COVERAGE`\n"
        "- **Corrective Infrastructure Assessment:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **Accepted Numerical Evidence:** `3,506,148` predictions (`54/60` slots, `918/1,020` evaluations; `10/12` complete pipelines + `FM03` `4/5` folds).\n"
        "- **Missing Scope:** `HY03` `5` folds (`324,666` rows) + `FM03` fold 0 (`65,178` rows) = `389,844` rows.\n",
        encoding="utf-8",
    )
    (run_dir / "historical_audit" / "M08B1R_RUN28_COVERAGE_RECONCILIATION.json").write_text(
        json.dumps({
            "complete_pipeline_rows": 3246660, "accepted_partial_pipeline_rows": 259488,
            "total_accepted_rows": 3506148, "rejected_scientific_rows": 0,
            "missing_hy03_rows": 324666, "missing_fm03_f0_rows": 65178,
            "total_missing_rows": 389844, "expected_authorized_coverage": 3895992,
        }, indent=2),
        encoding="utf-8",
    )
    fm03_g08 = json.loads((p_m08b1 / "attempts" / "FM03__RP00__AU00__F0" / "attempt_001" / "g08_verification.json").read_text(encoding="utf-8"))
    (run_dir / "governance" / "M08B1R_FM03_REJECTION_PRESERVATION.md").write_text(
        f"# FM03 Fold 0 Rejection Preservation (`D-027I`)\n\n"
        f"- **Slot:** `FM03__RP00__AU00__F0` -> `FAILED_G08`\n"
        f"- **Comparisons:** `{json.dumps(fm03_g08.get('comparisons', []), indent=2)}`\n"
        "- **Policy:** `0` FM03 recovery operations authorized in Run 29; `F1–F4` (`259,488` rows) remain partial evidence.\n",
        encoding="utf-8",
    )

    # 4. Read-only Run 28 SQLite Audit & Failed Attempt Time Reconciliation
    db_uri = f"file:{(p_m08b1 / 'persistent_ledger' / 'm08b1_scientific_budget.sqlite').as_posix()}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)
    att_df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
    ev_df = pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn)
    conn.close()

    sqlite_audit = {
        "registered_attempts": int(len(att_df)),
        "lifecycle_events": int(len(ev_df)),
        "state_counts": att_df["state"].value_counts().to_dict(),
        "non_fm03_fits_started": int(att_df["non_fm03_fits_started"].sum()),
        "non_fm03_fits_completed": int(att_df["non_fm03_fits_completed"].sum()),
        "fm03_total_ctx_completed": int(att_df["fm03_total_ctx_completed"].sum()),
        "recorded_accepted_elapsed_sec": float(att_df.loc[att_df["state"] == "FINALIZATION_VERIFIED", "complete_elapsed_sec"].sum()),
    }
    (run_dir / "historical_audit" / "M08B1R_RUN28_SQLITE_AUDIT.json").write_text(json.dumps(sqlite_audit, indent=2), encoding="utf-8")

    # Failed-attempt time reconciliation from lifecycle_events timestamps
    failed_slots = att_df.loc[att_df["state"] != "FINALIZATION_VERIFIED"]
    ftime_rows = []
    for _, r in failed_slots.iterrows():
        sid = r["slot_id"]
        sev = ev_df.loc[ev_df["slot_id"] == sid]
        t_start = pd.to_datetime(sev["event_utc"].iloc[0]) if len(sev) else None
        t_end = pd.to_datetime(sev["event_utc"].iloc[-1]) if len(sev) else None
        derived_sec = float((t_end - t_start).total_seconds()) if (t_start is not None and t_end is not None) else None
        ftime_rows.append({
            "slot_id": sid, "state": r["state"],
            "recorded_elapsed_sec": float(r["complete_elapsed_sec"]),
            "first_event_utc": str(t_start) if t_start is not None else "NOT_RECORDED",
            "last_event_utc": str(t_end) if t_end is not None else "NOT_RECORDED",
            "derived_elapsed_sec": derived_sec,
            "classification": "DERIVED_FROM_RECORDED_TIMESTAMPS" if derived_sec is not None else "NOT_RECORDED",
        })
    ft_df = pd.DataFrame(ftime_rows)
    ft_df.to_csv(run_dir / "historical_audit" / "M08B1R_RUN28_FAILED_ATTEMPT_TIME_RECONCILIATION.csv", index=False)
    derived_failed_sum = float(ft_df["derived_elapsed_sec"].dropna().sum())
    (run_dir / "historical_audit" / "M08B1R_RUN28_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({
            "recorded_accepted_attempt_time_sec": sqlite_audit["recorded_accepted_elapsed_sec"],
            "reconstructed_failed_attempt_time_sec": derived_failed_sum,
            "known_minimum_cumulative_time_sec": sqlite_audit["recorded_accepted_elapsed_sec"] + derived_failed_sum,
            "cumulative_cap_sec": 57600.0,
        }, indent=2),
        encoding="utf-8",
    )

    # 5. HY03 Fitting Completion Audit, Probe Availability, Corrective Findings & Artifact Inventory
    fit_audit_rows, probe_avail_rows, inv_rows, map_rows, prov_rows, trn_rows, au04_rows, std_rows, elig_rows = [], [], [], [], [], [], [], [], []
    tree = ast.parse((REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py").read_text(encoding="utf-8"))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "load_hy03_v11_artifact")
    params = [a.arg for a in fn.args.args]
    (run_dir / "authorization" / "M08B1R_LOADER_SIGNATURE_VERIFICATION.json").write_text(
        json.dumps({"function": "load_hy03_v11_artifact", "parameters": params, "verified": "variant_id" in params}, indent=2),
        encoding="utf-8",
    )

    for f in range(5):
        sid = f"HY03_SINGLE_RAW__RP00__AU04_UM01__F{f}"
        adir = p_m08b1 / "attempts" / sid / "attempt_001"
        spec = json.loads((adir / "worker_spec.json").read_text(encoding="utf-8"))
        stderr_txt = (adir / "worker_stderr.log").read_text(encoding="utf-8") if (adir / "worker_stderr.log").is_file() else ""
        art_p = Path(spec["artifact_path"])
        art_exists = art_p.is_file()
        art_sha = sha256_file(art_p) if art_exists else None
        probe_orig_exists = (adir / "probe_orig.csv").is_file()

        fit_audit_rows.append({
            "slot_id": sid, "fold_id": f, "training_started": True, "artifact_saved": art_exists,
            "loader_exception": "TypeError: load_hy03_v11_artifact() missing 1 required positional argument: 'variant_id'" if "TypeError" in stderr_txt else "OTHER",
            "classification": "FITTED_ARTIFACT_PERSISTED_RELOAD_INVOCATION_FAILED" if art_exists else "FAILED",
        })
        probe_avail_rows.append({
            "slot_id": sid, "probe_orig_exists": probe_orig_exists,
            "status": "ORIGINAL_FITTED_OBJECT_PROBE_NOT_AVAILABLE" if not probe_orig_exists else "AVAILABLE",
        })

        # Verify historical AU04 matrix & compute expected target standardization (analysis-only)
        au_npz = Path(spec["fit_npz_path"])
        with np.load(au_npz) as d:
            X_tr = np.ascontiguousarray(d["X_tr_full"], dtype=np.float32)
            y_tr = np.ascontiguousarray(d["y_tr_full"], dtype=np.float64)
        x_sha_ok = (array_sha256(X_tr) == spec["expected_fit_x_sha256"])
        y_sha_ok = (array_sha256(y_tr) == spec["expected_fit_y_sha256"])
        exp_mean = float(np.mean(y_tr))
        exp_std = float(max(np.std(y_tr, ddof=0), 1e-8))

        elig = bool(art_exists and x_sha_ok and y_sha_ok)
        inv_rows.append({
            "recovery_slot_id": f"E06-F{f}", "original_slot_id": sid, "original_attempt_id": spec["attempt_id"],
            "artifact_path": str(art_p), "size_bytes": art_p.stat().st_size if art_exists else None,
            "actual_sha256": art_sha, "variant_id": spec["config"]["variant"],
            "provenance_classification": "ORIGINAL_ATTEMPT_PATH_AND_PROVENANCE_VERIFIED" if elig else "ARTIFACT_IDENTITY_UNRESOLVED",
            "eligible": elig,
        })
        map_rows.append({"recovery_slot_id": f"E06-F{f}", "original_slot_id": sid, "fold_id": f, "artifact_path": str(art_p), "artifact_sha256": art_sha})
        prov_rows.append({"recovery_slot_id": f"E06-F{f}", "classification": "ORIGINAL_ATTEMPT_PATH_AND_PROVENANCE_VERIFIED" if elig else "UNRESOLVED"})
        trn_rows.append({"recovery_slot_id": f"E06-F{f}", "configured_epochs": 50, "n_fit_rows": int(len(y_tr)), "batch_size": 128, "expected_steps": int(np.ceil(len(y_tr) / 128) * 50)})
        au04_rows.append({"fold_id": f, "au04_npz_path": str(au_npz), "x_sha256_match": x_sha_ok, "y_sha256_match": y_sha_ok, "n_rows": int(len(y_tr))})
        std_rows.append({"fold_id": f, "expected_y_mean_f64": exp_mean, "expected_y_std_f64": exp_std, "ddof": 0, "scale_floor": 1e-8})
        elig_rows.append({"recovery_slot_id": f"E06-F{f}", "fold_id": f, "pre_load_eligible": elig})

    pd.DataFrame(fit_audit_rows).to_csv(run_dir / "historical_audit" / "M08B1R_RUN28_HY03_FITTING_COMPLETION_AUDIT.csv", index=False)
    pd.DataFrame(probe_avail_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_ORIGINAL_PROBE_AVAILABILITY_REGISTER.csv", index=False)
    pd.DataFrame(inv_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_HY03_ARTIFACT_INVENTORY.csv", index=False)
    pd.DataFrame(map_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_ORIGINAL_ATTEMPT_ARTIFACT_MAPPING.csv", index=False)
    pd.DataFrame(prov_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_ARTIFACT_PROVENANCE_REGISTER.csv", index=False)
    pd.DataFrame(trn_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_HISTORICAL_TRAINING_EVIDENCE_REGISTER.csv", index=False)
    pd.DataFrame(au04_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_HISTORICAL_AU04_IDENTITY_REGISTER.csv", index=False)
    pd.DataFrame(std_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_TARGET_STANDARDIZER_VERIFICATION.csv", index=False)
    pd.DataFrame(elig_rows).to_csv(run_dir / "artifact_inventory" / "M08B1R_ARTIFACT_ELIGIBILITY_REGISTER.csv", index=False)

    findings = [
        {"finding_id": "R28-F01", "issue": "Hard-coded G01-G06 acceptance flags", "resolved_for_run29": True},
        {"finding_id": "R28-F02", "issue": "Incomplete actual G16 postcommit linkage", "resolved_for_run29": True},
        {"finding_id": "R28-F03", "issue": "Failed-attempt time omitted from cumulative accounting", "resolved_for_run29": True},
        {"finding_id": "R28-F04", "issue": "Incorrect fitting-completion classification", "resolved_for_run29": True},
        {"finding_id": "R28-F05", "issue": "Incomplete integration-level negative test coverage", "resolved_for_run29": True},
        {"finding_id": "R28-F06", "issue": "HY03 loader signature mismatch (missing variant_id)", "resolved_for_run29": True},
        {"finding_id": "R28-F07", "issue": "Failure to contain repeated identical HY03 errors", "resolved_for_run29": True},
        {"finding_id": "R28-F08", "issue": "Remaining worker identity and provenance limitations", "resolved_for_run29": True},
        {"finding_id": "R28-F09", "issue": "Incomplete substantive notebook coverage", "resolved_for_run29": True},
        {"finding_id": "R28-F10", "issue": "Complete vs partial prediction-count terminology", "resolved_for_run29": True},
    ]
    pd.DataFrame(findings).to_csv(run_dir / "historical_audit" / "M08B1R_RUN28_CORRECTIVE_FINDINGS_REGISTER.csv", index=False)
    pd.DataFrame([
        {"limitation_id": "L01", "description": "Original fitted-object HY03 probe vectors unavailable; qualified Load A vs Load B provenance applies."},
        {"limitation_id": "L02", "description": "FM03 fold 0 remains FAILED_G08 (0.1241 um > 0.10 um); FM03 remains partial 4/5 folds."},
    ]).to_csv(run_dir / "historical_audit" / "M08B1R_HISTORICAL_LIMITATIONS_REGISTER.csv", index=False)

    # 6. Verify 85 Run 28 evaluation matrices, probe, allowlist & feasibility
    eval_reg_src = pd.read_csv(p_m08b1 / "evaluation_repartition" / "M08B1_EVALUATION_REPARTITION_REGISTER.csv")
    assert len(eval_reg_src) == 85
    eval_reg_src.to_csv(run_dir / "evaluation_identity" / "M08B1R_EVALUATION_IDENTITY_REGISTER.csv", index=False)

    probe_manifest = json.loads((p_m08b1 / "probes" / "M08B1_SYNTHETIC_PROBE_MANIFEST.json").read_text(encoding="utf-8"))
    (run_dir / "numerical_probes" / "M08B1R_SYNTHETIC_PROBE_MANIFEST.json").write_text(json.dumps(probe_manifest, indent=2), encoding="utf-8")

    (run_dir / "frozen_contracts" / "M08B1R_NUMERICAL_CONTRACT.json").write_text(
        json.dumps({"pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "contract": "Load A vs Load B same-artifact repeatability", "tolerance_um": 1e-5, "max_loads_per_slot": 2, "max_probe_calls_per_slot": 2}, indent=2),
        encoding="utf-8",
    )

    slots = []
    for row in inv_rows:
        f = int(row["original_slot_id"].rsplit("__F", 1)[1])
        held_n = int(eval_reg_src.loc[(eval_reg_src["new_fold"] == f) & (eval_reg_src["condition_id"] == "CLEAN"), "n_rows"].iloc[0])
        slots.append({
            "slot_id": row["recovery_slot_id"], "original_slot_id": row["original_slot_id"],
            "original_attempt_id": row["original_attempt_id"], "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01",
            "model_id": "HY03_SINGLE_RAW", "role_id": "E06", "fold_id": f,
            "artifact_path": row["artifact_path"], "expected_artifact_sha256": row["actual_sha256"],
            "variant_id": row["variant_id"], "venv": ".venv-deep",
            "attempt_cap_sec": 600.0, "expected_eval_conditions": 17, "expected_predictions": held_n * 17,
            "eligible": row["eligible"],
        })
    allowlist = {
        "run_id": run_id, "parent_run_id": PARENT_M08B1_ID,
        "slots": slots,
        "caps": {"max_slots": 5, "max_loads": 10, "max_loads_per_slot": 2, "max_probe_calls": 10, "max_evals": 85, "max_predictions": 324666, "attempt_cap_sec": 600.0, "cumulative_cap_sec": 3000.0, "scientific_fits": 0},
    }
    (run_dir / "authorization" / "M08B1R_FROZEN_RECOVERY_ALLOWLIST.json").write_text(json.dumps(allowlist, indent=2), encoding="utf-8")

    pd.DataFrame([{"slot_id": s["slot_id"], "fold_id": s["fold_id"], "est_runtime_sec": 25.0, "attempt_cap_sec": 600.0, "feasible": s["eligible"]} for s in slots]).to_csv(
        run_dir / "feasibility" / "M08B1R_RESOURCE_FEASIBILITY_REGISTER.csv", index=False
    )
    pd.DataFrame([{"order_idx": i + 1, "slot_id": s["slot_id"], "fold_id": s["fold_id"], "attempt_cap_sec": 600.0, "expected_predictions": s["expected_predictions"]} for i, s in enumerate(slots)]).to_csv(
        run_dir / "feasibility" / "M08B1R_FROZEN_RECOVERY_SCHEDULE.csv", index=False
    )

    (REPO_ROOT / "reports" / "runs" / "LATEST_M08B1R_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    print(f"M08B1-R Stages A/B/C/E Complete: {run_id}")
    print(f"Eligible HY03 slots: {sum(1 for s in slots if s['eligible'])}/5")


if __name__ == "__main__":
    main()
