"""Run 32 (M08R-B) Stages I & J:
Bounded RF03 conditional scientific evaluation and RF05 3-fold disposition under m08rb_scientific_budget.sqlite.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08rb_gates import evaluate_g01_g16, get_process_peak_rss_mb
from src.evaluation.m08rb_ledger import init_ledger, reserve_attempt, transition_attempt
from src.reference.aed_original_port_v2 import AEDOriginalPortV2

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
EVAL_DIR = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "worker_inputs" / "eval_label_free"
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RB_RUN.txt").read_text(encoding="utf-8").strip())
LEDGER_DB = RUN_DIR / "persistent_ledgers" / "m08rb_scientific_budget.sqlite"

CONDITIONS = [
    "CLEAN", "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40", "P09_bright_p40",
    "P10_contrast_06", "P11_gamma_07", "P12_gamma_15", "P13_illum_grad_20",
    "P14_impulse_002", "P15_downsample_4", "P16_combined",
]
PI2MI = 1000.0 * 25.4 / 6400.0


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def build_condition_stacks(cond: str, meta_df: pd.DataFrame) -> tuple[np.ndarray, np.ndarray, np.ndarray, pd.DataFrame]:
    parts_x, parts_sid = [], []
    for f in range(3):
        z = np.load(EVAL_DIR / f"fold_{f}__{cond}.npz")
        parts_x.append(z["X_val"])
        parts_sid.append(z["source_row_id"])
    X_all = np.concatenate(parts_x, axis=0)
    sid_all = np.concatenate(parts_sid, axis=0)
    idx_df = pd.DataFrame({"source_row_id": sid_all, "_pos": np.arange(len(sid_all))}).merge(meta_df, on="source_row_id", how="inner")
    assert len(idx_df) == 19098, f"Expected 19098 rows for {cond}, got {len(idx_df)}"
    idx_df = idx_df.sort_values(["Series", "Image", "Gridline", "Stage"]).reset_index(drop=True)
    X_ord = X_all[idx_df["_pos"].to_numpy()]
    return X_ord, idx_df["Stage"].to_numpy(dtype=np.int64), idx_df["source_row_id"].to_numpy(dtype=np.int64), idx_df


def main() -> None:
    manifest_p = RUN_DIR / "source_snapshots" / "M08RB_PREEXECUTION_SOURCE_MANIFEST.json"
    src_hashes = json.loads(manifest_p.read_text(encoding="utf-8"))["files"]
    auth_hash = sha256_file(RUN_DIR / "governance" / "M08RB_RESEARCHER_AUTHORIZATION.md")

    sci_allowlist = {
        "RF03_SCI_ATTEMPT": {"candidate_id": "RF03", "fold_id": None, "ceiling_sec": 600.0},
        "RF05_F0": {"candidate_id": "RF05", "fold_id": 0, "ceiling_sec": 1800.0},
        "RF05_F1": {"candidate_id": "RF05", "fold_id": 1, "ceiling_sec": 1800.0},
        "RF05_F2": {"candidate_id": "RF05", "fold_id": 2, "ceiling_sec": 1800.0},
    }
    (RUN_DIR / "scientific_attempts" / "M08RB_SCIENTIFIC_ATTEMPT_ALLOWLIST.json").write_text(json.dumps(sci_allowlist, indent=2), encoding="utf-8")
    init_ledger(LEDGER_DB, "scientific", RUN_DIR.name, auth_hash, json.dumps(sci_allowlist), sha256_file(manifest_p), 4, 6000.0)

    allowed_cands = {"RF03", "RF05"}
    allowed_attempts = set(sci_allowlist.keys())

    # 1. Record RF05 F0, F1, F2 as BLOCKED_PROCEDURE_IDENTITY
    attempt_reg, op_reg, res_reg = [], [], []
    for aid, fid in [("RF05_F0", 0), ("RF05_F1", 1), ("RF05_F2", 2)]:
        reserve_attempt(LEDGER_DB, RUN_DIR.name, aid, "RF05", fid, 1800.0, allowed_cands, allowed_attempts, src_hashes, src_hashes)
        transition_attempt(
            LEDGER_DB, RUN_DIR.name, aid, "BLOCKED",
            detail="BLOCKED_PROCEDURE_IDENTITY: unresolved D-030I lr 0.001..0.00001 vs M05C constant lr=0.001",
            elapsed_sec=0.0, fits_executed=0, evals_executed=0, preds_generated=0, preds_accepted=0,
            disposition="BLOCKED_PROCEDURE_IDENTITY", error_msg="Unresolved LR schedule conflict",
        )
        attempt_reg.append({"attempt_id": aid, "candidate_id": "RF05", "fold_id": fid, "state": "BLOCKED", "disposition": "BLOCKED_PROCEDURE_IDENTITY", "elapsed_sec": 0.0})
        op_reg.append({"attempt_id": aid, "fits_executed": 0, "evals_executed": 0, "preds_generated": 0, "preds_accepted": 0})
        res_reg.append({"attempt_id": aid, "elapsed_sec": 0.0, "peak_rss_mb": None, "cuda_alloc_mb": None})

    # 2. Execute RF03_SCI_ATTEMPT
    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    meta_df = raw_df[["source_row_id", "Series", "Image", "Gridline", "Stage"]].copy()
    target_df = raw_df[["source_row_id", "MANwidth", "AEDwidth"]].copy()

    reserve_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "RF03", None, 600.0, allowed_cands, allowed_attempts, src_hashes, src_hashes)
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "STARTED")
    t0 = time.monotonic()

    port = AEDOriginalPortV2()
    X_clean, st_clean, sid_clean, idx_clean = build_condition_stacks("CLEAN", meta_df)
    res_clean = port.predict_stacks(X_clean, st_clean)
    transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "CLEAN_REPRODUCTION_COMPLETED")

    # Separate reproduction verification against stored AEDwidth
    clean_ev = pd.DataFrame({
        "source_row_id": sid_clean,
        "Series": idx_clean["Series"],
        "Image": idx_clean["Image"],
        "Gridline": idx_clean["Gridline"],
        "Stage": idx_clean["Stage"],
        "rf03_v2_px": res_clean["widths_px"],
        "rf03_v2_um": res_clean["widths_um"],
        "v2_status": res_clean["statuses"],
    }).merge(target_df, on="source_row_id", how="inner")

    clean_ev["stored_aed_px"] = np.round(clean_ev["AEDwidth"] / PI2MI).astype(np.int64)
    clean_ev["px_diff"] = clean_ev["rf03_v2_px"] - clean_ev["stored_aed_px"]
    clean_ev["abs_um_diff"] = np.abs(clean_ev["rf03_v2_um"] - clean_ev["AEDwidth"])
    clean_ev["signed_um_diff"] = clean_ev["rf03_v2_um"] - clean_ev["AEDwidth"]
    clean_ev["exact_px_match"] = (clean_ev["v2_status"] == "OK") & (clean_ev["px_diff"] == 0)
    clean_ev["within_tol_1e4"] = (clean_ev["v2_status"] == "OK") & (clean_ev["abs_um_diff"] <= 0.0001)

    n_valid = int((clean_ev["v2_status"] == "OK").sum())
    n_unsup = int(res_clean["unsupported_stacks"])
    n_px_match = int(clean_ev["exact_px_match"].sum())
    n_tol_match = int(clean_ev["within_tol_1e4"].sum())
    valid_diffs = clean_ev.loc[clean_ev["v2_status"] == "OK", "abs_um_diff"]
    max_diff = float(valid_diffs.max()) if len(valid_diffs) else float("inf")
    gate_pass = (n_valid == 19098) and (n_unsup == 0) and (n_px_match == 19098) and (max_diff <= 0.0001)

    repro_metrics = {
        "n_total": 19098,
        "n_valid": n_valid,
        "unsupported_stacks": n_unsup,
        "exact_px_match_count": n_px_match,
        "within_0_0001_um_count": n_tol_match,
        "mean_abs_discrepancy_um": float(valid_diffs.mean()) if len(valid_diffs) else None,
        "median_abs_discrepancy_um": float(valid_diffs.median()) if len(valid_diffs) else None,
        "p90_abs_discrepancy_um": float(np.percentile(valid_diffs, 90)) if len(valid_diffs) else None,
        "p95_abs_discrepancy_um": float(np.percentile(valid_diffs, 95)) if len(valid_diffs) else None,
        "p99_abs_discrepancy_um": float(np.percentile(valid_diffs, 99)) if len(valid_diffs) else None,
        "max_abs_discrepancy_um": max_diff,
        "gate_pass": gate_pass,
    }

    (RUN_DIR / "analysis" / "M08RB_AED_REPRODUCTION_METRICS.json").write_text(json.dumps(repro_metrics, indent=2), encoding="utf-8")
    (RUN_DIR / "analysis" / "M08RB_AED_CLEAN_REPRODUCTION_GATE.json").write_text(json.dumps({"gate_pass": gate_pass, **repro_metrics}, indent=2), encoding="utf-8")
    clean_ev.groupby("Series", as_index=False).agg(
        n=("source_row_id", "count"),
        px_matches=("exact_px_match", "sum"),
        mean_abs_diff_um=("abs_um_diff", "mean"),
        max_abs_diff_um=("abs_um_diff", "max"),
    ).to_csv(RUN_DIR / "analysis" / "M08RB_AED_REPRODUCTION_BY_SERIES.csv", index=False)
    clean_ev.groupby("Stage", as_index=False).agg(
        n=("source_row_id", "count"),
        px_matches=("exact_px_match", "sum"),
        mean_abs_diff_um=("abs_um_diff", "mean"),
        max_abs_diff_um=("abs_um_diff", "max"),
    ).to_csv(RUN_DIR / "analysis" / "M08RB_AED_REPRODUCTION_BY_STAGE.csv", index=False)

    if not gate_pass:
        el_rf03 = time.monotonic() - t0
        clean_ev.to_csv(RUN_DIR / "rejected_evidence" / "M08RB_AED_CLEAN_REPRODUCTION_EVIDENCE.csv", index=False)
        clean_ev[~clean_ev["exact_px_match"]].to_csv(RUN_DIR / "rejected_evidence" / "M08RB_AED_REPRODUCTION_DISCREPANCY_REGISTER.csv", index=False)
        (RUN_DIR / "analysis" / "M08RB_AED_CORRUPTION_CONTINUATION_DISPOSITION.json").write_text(
            json.dumps({"continuation_authorized": False, "reason": "D-030F CLEAN reproduction gate FAILED; P01-P16 not executed per D-030G"}, indent=2),
            encoding="utf-8",
        )
        (RUN_DIR / "analysis" / "M08RB_AED_FINAL_SCIENTIFIC_DISPOSITION.md").write_text(
            f"# RF03 Final Scientific Disposition\n\n- **Status:** `CLEAN_REPRODUCTION_FAILED`\n- **Exact Pixel Matches:** `{n_px_match}/19098`\n- **Unsupported Stacks:** `{n_unsup}/3183`\n- **Max Abs Discrepancy:** `{max_diff}` µm\n- **P01–P16 Continuation:** `NOT_AUTHORIZED_STOPPED_AT_CLEAN`\n",
            encoding="utf-8",
        )
        transition_attempt(
            LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "FAILED",
            detail="D-030F CLEAN reproduction gate failed; P01-P16 halted",
            elapsed_sec=el_rf03, fits_executed=0, evals_executed=1, preds_generated=19098, preds_accepted=0,
            disposition="CLEAN_REPRODUCTION_FAILED", error_msg=f"px_match={n_px_match}/19098, unsup_stacks={n_unsup}",
        )
        attempt_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "candidate_id": "RF03", "fold_id": None, "state": "FAILED", "disposition": "CLEAN_REPRODUCTION_FAILED", "elapsed_sec": el_rf03})
        op_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "fits_executed": 0, "evals_executed": 1, "preds_generated": 19098, "preds_accepted": 0})
        res_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "elapsed_sec": el_rf03, "peak_rss_mb": get_process_peak_rss_mb(), "cuda_alloc_mb": None})
    else:
        # Gate passed! Continue P01..P16 in same 600s attempt
        clean_ev.to_csv(RUN_DIR / "accepted_predictions" / "M08RB_AED_CLEAN_REPRODUCTION_EVIDENCE.csv", index=False)
        pd.DataFrame(columns=["source_row_id"]).to_csv(RUN_DIR / "analysis" / "M08RB_AED_REPRODUCTION_DISCREPANCY_REGISTER.csv", index=False)
        (RUN_DIR / "analysis" / "M08RB_AED_CORRUPTION_CONTINUATION_DISPOSITION.json").write_text(
            json.dumps({"continuation_authorized": True, "conditions_evaluated": 17}, indent=2),
            encoding="utf-8",
        )
        transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "NUMERICAL_GATE_VERIFIED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "SCIENTIFIC_INFERENCE_AUTHORIZED")

        all_cond_dfs = []
        for cond in CONDITIONS:
            Xc, stc, sidc, idxc = build_condition_stacks(cond, meta_df)
            rc = port.predict_stacks(Xc, stc)
            assert rc["unsupported_stacks"] == 0 and np.all(np.isfinite(rc["widths_um"])), f"Failure on {cond}"
            cdf = pd.DataFrame({
                "permanent_model_id": "RF03",
                "implementation_id": "RF03_AED_ORIGINAL_PORT_V2",
                "condition_id": cond,
                "source_row_id": sidc,
                "Series": idxc["Series"],
                "Image": idxc["Image"],
                "Gridline": idxc["Gridline"],
                "Stage": idxc["Stage"],
                "native_px": rc["widths_px"],
                "y_pred_raw_um": rc["widths_um"],
                "y_pred_nonnegative_um": np.clip(rc["widths_um"], 0.0, None),
                "units": "um",
            }).merge(target_df[["source_row_id", "MANwidth"]], on="source_row_id", how="inner").rename(columns={"MANwidth": "y_true_um"})
            all_cond_dfs.append(cdf)

        full_df = pd.concat(all_cond_dfs, ignore_index=True)
        out_p = RUN_DIR / "accepted_predictions" / "RF03__AED_V2__all_17_conditions.csv.gz"
        full_df.to_csv(out_p, index=False, compression="gzip")
        pub_sha = sha256_file(out_p)
        el_rf03 = time.monotonic() - t0
        assert el_rf03 <= 600.0
        transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "EVALUATION_COMPLETED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "PRECOMMIT_VERIFIED")
        transition_attempt(LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "ACCEPTED_COMMITTED", publication_sha256=pub_sha)
        transition_attempt(
            LEDGER_DB, RUN_DIR.name, "RF03_SCI_ATTEMPT", "FINALIZATION_VERIFIED",
            elapsed_sec=el_rf03, fits_executed=0, evals_executed=17, preds_generated=len(full_df), preds_accepted=len(full_df),
            disposition="COMPLETE_REPRODUCED_REFERENCE",
        )
        (RUN_DIR / "analysis" / "M08RB_AED_FINAL_SCIENTIFIC_DISPOSITION.md").write_text(
            f"# RF03 Final Scientific Disposition\n\n- **Status:** `COMPLETE_REPRODUCED_REFERENCE` (`STORED_AEDWIDTH_REPRODUCTION_VERIFIED_ON_KRKCMD`)\n- **Conditions:** `17/17` (`324,666` predictions)\n- **Elapsed:** `{el_rf03:.3f} s <= 600.0 s`\n",
            encoding="utf-8",
        )
        attempt_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "candidate_id": "RF03", "fold_id": None, "state": "FINALIZATION_VERIFIED", "disposition": "COMPLETE_REPRODUCED_REFERENCE", "elapsed_sec": el_rf03})
        op_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "fits_executed": 0, "evals_executed": 17, "preds_generated": len(full_df), "preds_accepted": len(full_df)})
        res_reg.append({"attempt_id": "RF03_SCI_ATTEMPT", "elapsed_sec": el_rf03, "peak_rss_mb": get_process_peak_rss_mb(), "cuda_alloc_mb": None})

    pd.DataFrame(attempt_reg).to_csv(RUN_DIR / "scientific_attempts" / "M08RB_SCIENTIFIC_ATTEMPT_REGISTER.csv", index=False)
    pd.DataFrame(op_reg).to_csv(RUN_DIR / "scientific_attempts" / "M08RB_ACTUAL_OPERATION_REGISTER.csv", index=False)
    pd.DataFrame(res_reg).to_csv(RUN_DIR / "resource_evidence" / "M08RB_SCIENTIFIC_RESOURCE_USAGE.csv", index=False)
    reconcil = {
        "scientific_attempts_registered": 4,
        "scientific_fits_executed": 0,
        "scientific_evals_executed": sum(r["evals_executed"] for r in op_reg),
        "preds_generated": sum(r["preds_generated"] for r in op_reg),
        "preds_accepted": sum(r["preds_accepted"] for r in op_reg),
        "cumulative_elapsed_sec": sum(r["elapsed_sec"] for r in attempt_reg),
        "cumulative_cap_sec": 6000.0,
    }
    (RUN_DIR / "persistent_ledgers" / "M08RB_SCIENTIFIC_BUDGET_RECONCILIATION.json").write_text(json.dumps(reconcil, indent=2), encoding="utf-8")
    print(json.dumps({"repro": repro_metrics, "reconcil": reconcil}, indent=2))


if __name__ == "__main__":
    main()
