"""Run 30 (M08B2) Stages A/B: Governance, Run 29 & 5-Fold Closure, Parent Verification & Frozen LOSO Roster."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import socket
import sys
import zipfile

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

PARENT_M08B1R_ID = "M08B1R_20261204_012925_DESKTOP-CQB09OU"
PARENT_M08B1_ID = "M08B1_20261203_163201_DESKTOP-CQB09OU"
RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
LOSO_MANIFEST = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"
CKPT_PATH = Path.home() / ".cache" / "huggingface" / "hub" / "models--jingang--TabICL" / "snapshots" / "4dcd344ece2c00be9e831fdd35bed57b5ad83e19" / "tabicl-regressor-v2-20260212.ckpt"
CKPT_SHA256 = "0db9cb538f114e79026bf08f45f41ad8dd7ad2de2aaca9a5ca8cd3bd9748ae7a"
TIER_S_PROBE = REPO_ROOT / "reports" / "runs" / "M08AF_20261202_141256_DESKTOP-CQB09OU" / "synthetic_data" / "tier_S_probe.npz"

RUN29_ARCHIVES = [
    ("M08B1R_review_package.zip", 73, "692b13a94fce14b9f7e2c88dd26ffaa3c5deb68705c7188680f54d24f3f6b6ec"),
    ("M08B1R_execution_evidence.zip", 41, "7dab295a7710519ef40cc588bb8f4ace37de26c0ecf422c06358e9e4cda5cb8f"),
    ("M08B1R_prediction_evidence_HY03.zip", 2, "1b60beda50cb977dd0fb2eb3b8a71978dba1b93b8a53af17503dc1766a88815c"),
    ("M08B1R_numerical_probe_evidence.zip", 3, "c2fef8e1165a1a35480e51a7678ebd785f8451df38f0d71c0f0baa020c7d6c7c"),
    ("M08B1R_artifact_identity_evidence.zip", 9, "5d92926d6d30f335da6c5a82c5456e0e15692439fd8b59360b8296645d43c27d"),
    ("M08B1R_rejected_evidence.zip", 17, "e6717c5aec95f4163e14ecbe4f4c2fa5a78b8c0da443f9199cf6ec1128f0b893"),
]

SUBDIRS = [
    "governance", "historical_closure", "authorization", "source_snapshots", "controller",
    "integration_tests", "synthetic_readiness", "frozen_contracts", "split_identity",
    "augmentation_identity", "evaluation_identity", "feasibility", "persistent_ledger",
    "attempts", "fitted_artifacts", "foundation_contexts", "numerical_probes",
    "predictions", "rejected_evidence", "resource_evidence", "independent_verification",
    "scientific_analysis", "matched_protocol_analysis", "figures", "notebook",
    "future_planning", "handoff",
]

LOSO_ROSTER = [
    {"role_id": "E01/B01", "model_id": "ML01", "pipeline_id": "ML01__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv", "track": "BOTH", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E05", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU02", "representation": "RP05", "augmentation": "AU02", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E07", "model_id": "ML01", "pipeline_id": "ML01__RP05__AU04", "representation": "RP05", "augmentation": "AU04", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E10", "model_id": "ML01", "pipeline_id": "ML01__RP02__AU04", "representation": "RP02", "augmentation": "AU04", "venv": ".venv", "track": "TRACK_II", "config": {"n_estimators": 300, "max_depth": 35, "max_features": 1.0, "min_samples_leaf": 3, "n_jobs": 16, "random_state": 42}},
    {"role_id": "E09", "model_id": "DL03", "pipeline_id": "DL03__RP05__AU03", "representation": "RP05", "augmentation": "AU03", "venv": ".venv-deep", "track": "TRACK_II", "config": {"hidden_sizes": [512, 256, 128], "lr": 0.08, "batch_size": 128, "n_epochs": 140, "use_early_stopping": False, "val_fraction": 0.0, "random_state": 42, "device": "cuda:0"}},
    {"role_id": "E06", "model_id": "HY03_SINGLE_RAW", "pipeline_id": "HY03_SINGLE_RAW__RP00__AU04_UM01", "representation": "RP00", "augmentation": "AU04", "venv": ".venv-deep", "track": "TRACK_II", "config": {"architecture_version": "HY03_v1.1_DeterministicEquivalentPooling", "variant": "HY03-V01", "epochs": 50, "batch_size": 128, "lr": 0.001, "weight_decay": 0.0001, "seed": 42}},
    {"role_id": "B11", "model_id": "SG06", "pipeline_id": "SG06__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv-signal-hydra", "track": "TRACK_I", "config": {"n_kernels": 8, "n_groups": 64, "n_jobs": 16, "random_state": 42}},
    {"role_id": "B09", "model_id": "FM03", "pipeline_id": "FM03__RP00__AU00", "representation": "RP00", "augmentation": "AU00", "venv": ".venv-foundation", "track": "TRACK_I", "config": {"n_estimators": 16, "batch_size": 1, "offload_mode": "cpu", "use_amp": "auto", "use_fa3": False, "random_state": 42, "allow_auto_download": False, "device": "cuda"}},
]

FOLD_SERIES_MAP = {
    0: ("CMd_0.23_20mths", 5844, 13254),
    1: ("CMd_0.23_2mths", 3936, 15162),
    2: ("CMd_0.28_20mths", 2292, 16806),
    3: ("CMd_0.28_2mths", 7026, 12072),
}


def _sha_json(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08B2_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for s in SUBDIRS:
        (run_dir / s).mkdir(parents=True, exist_ok=True)

    p_m08b1 = REPO_ROOT / "reports" / "runs" / PARENT_M08B1_ID
    p_m08b1r = REPO_ROOT / "reports" / "runs" / PARENT_M08B1R_ID
    assert p_m08b1.is_dir() and p_m08b1r.is_dir()

    # 1. Verify Run 29 parent ZIPs
    r29_rows = []
    for zname, exp_cnt, exp_sha in RUN29_ARCHIVES:
        zp = REPO_ROOT / "for_review" / zname
        assert zp.is_file(), f"Missing {zp}"
        act_sha = sha256_file(zp)
        with zipfile.ZipFile(zp, "r") as zf:
            bad = zf.testzip()
            names = zf.namelist()
            mdf = pd.read_csv(zf.open("INTERNAL_SHA256_MANIFEST.csv"))
            bytes_ok = all(_sha256_bytes(zf.read(r["entry_name"])) == r["sha256"] for _, r in mdf.iterrows())
        assert act_sha == exp_sha and len(names) == exp_cnt and bad is None and bytes_ok, f"Archive mismatch: {zname}"
        r29_rows.append({"archive": zname, "size_bytes": zp.stat().st_size, "entries": len(names), "internal_entries": len(mdf), "sha256": act_sha, "verified": True})

    tot_e = sum(r["entries"] for r in r29_rows)
    tot_i = sum(r["internal_entries"] for r in r29_rows)
    assert tot_e == 145 and tot_i == 139
    (run_dir / "historical_closure" / "M08B2_PARENT_ARCHIVE_VERIFICATION.json").write_text(
        json.dumps({"run_id": run_id, "total_entries": tot_e, "total_internal_entries": tot_i, "archives": r29_rows, "all_verified": True}, indent=2),
        encoding="utf-8",
    )

    # 2. Before-env & protected-file baseline
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "resource_evidence" / "M08B2_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2), encoding="utf-8"
    )
    prot_paths = [
        RAW_CSV,
        REPO_ROOT / "configs" / "model_registry.yaml",
        LOSO_MANIFEST,
        REPO_ROOT / "src" / "features" / "m07a_representations.py",
        REPO_ROOT / "src" / "features" / "m07c_hy03_inputs.py",
        REPO_ROOT / "src" / "evaluation" / "m07c_hy03_persistence_v1_1.py",
        p_m08b1 / "persistent_ledger" / "m08b1_scientific_budget.sqlite",
        p_m08b1r / "persistent_ledger" / "m08b1r_recovery_budget.sqlite",
    ] + [p_m08b1 / "fitted_artifacts" / f"HY03_SINGLE_RAW__RP00__AU04_UM01__F{f}.pt" for f in range(5)]
    pd.DataFrame([{"path": str(p), "exists": p.is_file(), "sha256": sha256_file(p) if p.is_file() else None} for p in prot_paths]).to_csv(
        run_dir / "historical_closure" / "M08B2_PROTECTED_FILE_REGISTER.csv", index=False
    )

    # 3. Governance & Historical Closure Addenda
    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    d028_pos = dec_txt.find("## D-028A")
    assert d028_pos != -1
    (run_dir / "governance" / "M08B2_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08B2 Researcher Authorization (`D-028A`–`D-028L`)\n\n- **Run ID:** `{run_id}`\n\n" + dec_txt[d028_pos:],
        encoding="utf-8",
    )
    (run_dir / "historical_closure" / "M08B2_RUN29_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 29 (`M08B1-R`) Researcher Acceptance Addendum (`D-028A`)\n\n"
        f"- **Parent Run ID:** `{PARENT_M08B1R_ID}`\n"
        "- **Status:** `FAILED`\n"
        "- **Recovery Attempts / Blocked Slots / Accepted / New Predictions / New Fits:** `5` / `5` `BLOCKED_FITTED_STATE` / `0` / `0` / `0`\n"
        "- **Recorded Failed-Attempt Time:** `17.595 s`\n"
        "- **Preserved Evidence:** Run 28 `load_hy03_v11_artifact()` missing `variant_id` `TypeError` and Run 29 `KeyError: 'mean'` in `_verify_loaded_state` preserved without repetition.\n",
        encoding="utf-8",
    )
    (run_dir / "historical_closure" / "M08B2_FIVE_FOLD_CLOSURE_ADDENDUM.md").write_text(
        "# Five-Fold Sensitivity Closure Addendum (`D-028B`)\n\n"
        "- **Final Status:** `CLOSED_WITH_PARTIAL_SCIENTIFIC_COVERAGE`\n"
        "- **Accepted Coverage:** `10/12` complete pipelines (`3,246,660` rows) + `4/5` `FM03` folds (`259,488` rows) = `3,506,148` total accepted predictions (`54/60` slots, `918/1,020` evals).\n"
        "- **Missing Scope:** `HY03` `5` folds (`324,666` rows) + `FM03` fold 0 (`65,178` rows, `FAILED_G08` `0.124099731 µm > 0.10 µm`). No further five-fold recovery authorized.\n",
        encoding="utf-8",
    )
    (run_dir / "historical_closure" / "M08B2_HISTORICAL_OPERATION_ACCOUNTING_ERRATUM.md").write_text(
        "# Historical Operation Accounting Erratum (`D-028C`)\n\n"
        "- **Run 29 Ledger Counters:** Recorded `loads_started=10` and `probe_calls_started=10` (reserved capacity upon worker spawn), `loads_completed=0`, `probe_calls_completed=0`.\n"
        "- **Inspected Execution Path:** `5` `Load A` invocations returned and failed inside `_verify_loaded_state` (`KeyError: 'mean'`); `0` `Load B` invocations and `0` synthetic probe calls were actually reached.\n"
        "- **Expected HY03 Steps:** `59,800` 5-fold optimizer steps is a calculated expectation, not a measured count.\n",
        encoding="utf-8",
    )
    (run_dir / "historical_closure" / "M08B2_HISTORICAL_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({
            "run28_recorded_accepted_time_sec": 20053.231,
            "run28_reconstructed_failed_time_sec": 1303.402455,
            "run28_combined_reconciled_time_sec": 21356.633455,
            "run29_recorded_failed_time_sec": 17.595,
            "budget_transfer_to_run30": 0.0,
        }, indent=2),
        encoding="utf-8",
    )
    pd.DataFrame([
        {"limitation_id": "H-L01", "description": "Run 28/29 5-fold sensitivity closed as PARTIAL_SCIENTIFIC_COVERAGE (10/12 complete, FM03 4/5, HY03 0/5)."},
        {"limitation_id": "H-L02", "description": "Run 29 copied Run 28 scientific tables are classified as PRESERVED_HISTORICAL_SCIENTIFIC_ANALYSIS."},
        {"limitation_id": "H-L03", "description": "Run 28 failed-attempt time (1303.402455 s) is timestamp-derived, not monotonic measured."},
    ]).to_csv(run_dir / "historical_closure" / "M08B2_HISTORICAL_LIMITATIONS_REGISTER.csv", index=False)

    # 4. Freeze 8-pipeline LOSO roster, configurations, numerical contracts & schedule
    roster_rows = []
    allow_pipelines = {}
    for p in LOSO_ROSTER:
        cfg_sha = _sha_json(p["config"])
        proc_fp = _sha_json({"pipeline_id": p["pipeline_id"], "model_id": p["model_id"], "rep": p["representation"], "aug": p["augmentation"], "cfg_sha": cfg_sha, "venv": p["venv"]})
        roster_rows.append({**p, "config_json": json.dumps(p["config"], sort_keys=True), "config_sha256": cfg_sha, "procedure_fingerprint": proc_fp})
        allow_pipelines[p["pipeline_id"]] = {**p, "config_sha256": cfg_sha, "procedure_fingerprint": proc_fp}

    pd.DataFrame(roster_rows).to_csv(run_dir / "authorization" / "M08B2_FROZEN_PIPELINE_REGISTER.csv", index=False)
    (run_dir / "authorization" / "M08B2_FROZEN_MODEL_CONFIGURATIONS.json").write_text(json.dumps({p["pipeline_id"]: p["config"] for p in LOSO_ROSTER}, indent=2), encoding="utf-8")
    (run_dir / "authorization" / "M08B2_FROZEN_PROCEDURE_CONTRACTS.json").write_text(json.dumps(allow_pipelines, indent=2), encoding="utf-8")

    num_contracts = {
        "ML01": {"tolerance_um": 1e-6, "comparison": "orig_vs_reloaded"},
        "DL03": {"tolerance_um": 1e-4, "comparison": "orig_vs_reloaded"},
        "HY03_SINGLE_RAW": {"tolerance_um": 1e-5, "comparison": "orig_vs_reloaded", "expected_params": 63169},
        "SG06": {"tolerance_um": 1e-4, "comparison": "orig_vs_reloaded"},
        "FM03": {"tolerance_um": 0.10, "comparison": "A1_A2_B1_B2", "checkpoint_path": str(CKPT_PATH), "checkpoint_sha256": CKPT_SHA256},
    }
    (run_dir / "frozen_contracts" / "M08B2_NUMERICAL_CONTRACT_REGISTER.json").write_text(json.dumps(num_contracts, indent=2), encoding="utf-8")
    (run_dir / "frozen_contracts" / "M08B2_EXPECTED_SCIENTIFIC_SCOPE.json").write_text(
        json.dumps({"pipelines": 8, "folds": 4, "primary_slots": 32, "non_fm03_fits": 28, "fm03_primary_contexts": 4, "fm03_total_contexts_max": 8, "eval_conditions": 544, "max_predictions": 2597328, "non_fm03_cap_sec": 1800.0, "fm03_cap_sec": 7200.0, "cumulative_cap_sec": 43200.0}, indent=2),
        encoding="utf-8",
    )

    sched_rows = []
    idx = 0
    for p in LOSO_ROSTER:
        for f in range(4):
            idx += 1
            ser, held_n, fit_n = FOLD_SERIES_MAP[f]
            cap_s = 7200.0 if p["model_id"] == "FM03" else 1800.0
            sched_rows.append({"order_idx": idx, "slot_id": f"{p['pipeline_id']}__L{f}", "pipeline_id": p["pipeline_id"], "model_id": p["model_id"], "role_id": p["role_id"], "fold_id": f, "heldout_series": ser, "held_out_rows": held_n, "fitting_rows": fit_n, "attempt_cap_sec": cap_s, "expected_predictions": held_n * 17})
    pd.DataFrame(sched_rows).to_csv(run_dir / "feasibility" / "M08B2_FROZEN_SCIENTIFIC_SCHEDULE.csv", index=False)

    (run_dir / "authorization" / "M08B2_FROZEN_SCIENTIFIC_ALLOWLIST.json").write_text(
        json.dumps({"run_id": run_id, "pipelines": allow_pipelines, "fold_series_map": FOLD_SERIES_MAP, "probe_npz": str(TIER_S_PROBE), "caps": {"max_slots": 32, "max_non_fm03_fits": 28, "max_fm03_primary_contexts": 4, "max_fm03_total_contexts": 8, "max_evals": 544, "max_predictions": 2597328, "cumulative_cap_sec": 43200.0}}, indent=2),
        encoding="utf-8",
    )

    (REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    print(f"M08B2 Stages A/B Complete: {run_id}")
    print(f"Verified 6 Run 29 ZIPs (145 entries / 139 manifest); froze 8-pipeline LOSO roster (32 slots).")


if __name__ == "__main__":
    main()
