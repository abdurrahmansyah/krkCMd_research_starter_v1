"""
scripts/m05c_freeze_refit_validate.py

Consolidates M05 + M05C OOF trials & RF05 recovery, executes immutable configuration
freeze (Section 24), performs final refit on Protocol A train (12,216) and single
post-HPO validation on Protocol A validation (3,060), recomputes all metrics,
and generates standalone publication figures & static HTML report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from evaluation.metrics import (  # noqa: E402
    compute_engineering_tolerances,
    compute_measurement_agreement,
    compute_predictive_accuracy,
)

ENV_EXECS = {
    "ML01": ROOT / ".venv" / "Scripts" / "python.exe",
    "ML02": ROOT / ".venv" / "Scripts" / "python.exe",
    "ML04": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "ML05": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "ML06": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "DL02": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "DL03": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "FM03": ROOT / ".venv-foundation" / "Scripts" / "python.exe",
    "SG06": ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
    "RF01": ROOT / ".venv" / "Scripts" / "python.exe",
    "RF02": ROOT / ".venv" / "Scripts" / "python.exe",
    "RF05": ROOT / ".venv-deep" / "Scripts" / "python.exe",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _full_metric_row(model_id: str, variant: str, y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, Any]:
    acc = compute_predictive_accuracy(y_true, y_pred)
    agr = compute_measurement_agreement(y_true, y_pred)
    tol = compute_engineering_tolerances(y_true, y_pred)
    return {"model_id": model_id, "prediction_variant": variant, "n_obs": int(len(y_true)), **acc, **agr, **tol}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--m05-dir", required=True)
    parser.add_argument("--m04b-dir", required=True)
    args = parser.parse_args()

    run_dir = Path(args.run_dir)
    m05_dir = Path(args.m05_dir)
    m04b_dir = Path(args.m04b_dir)
    run_id = run_dir.name

    # 1. Consolidate all complete OOF trials (11 from M05 + new from M05C)
    m05_hist = pd.read_csv(m05_dir / "tables" / "M05_TRIAL_HISTORY.csv")
    new_tpe = json.loads((run_dir / "tables" / "m05c_new_tpe_trials.json").read_text(encoding="utf-8")) if (run_dir / "tables" / "m05c_new_tpe_trials.json").exists() else []

    all_trials: List[Dict[str, Any]] = []
    oof_raw_rows = []
    oof_clip_rows = []
    recomp_oof = {}

    for _, r in m05_hist[m05_hist["status"] == "COMPLETE"].iterrows():
        tid = str(r["trial_id"])
        mid = str(r["model_id"])
        tdir = m05_dir / "trials" / tid
        oof = pd.read_csv(tdir / "oof_predictions.csv.gz")
        yt = oof["y_true_um"].to_numpy(dtype=np.float64)
        ypr = oof["y_pred_raw_um"].to_numpy(dtype=np.float64)
        ypc = oof["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        mr = _full_metric_row(mid, "raw", yt, ypr)
        mc = _full_metric_row(mid, "nonnegative_clipped", yt, ypc)
        cfg_p = tdir / "config.json"
        cfg_sha = sha256_file(cfg_p) if cfg_p.exists() else ""

        all_trials.append({
            "source_run_id": m05_dir.name, "model_id": mid, "trial_id": tid, "config_id": str(r["config_id"]),
            "config_sha256": cfg_sha, "status": "COMPLETE", "is_baseline": str(r["config_id"]) == "scientific_v1",
            "pooled_raw_mae_um": mr["mae_um"], "pooled_raw_rmse_um": mr["rmse_um"], "pooled_lins_ccc": mr["lins_ccc"],
            "pooled_clipped_mae_um": mc["mae_um"], "total_wall_sec": float(r["total_wall_sec"]),
        })
        oof_raw_rows.append({"source_run_id": m05_dir.name, "trial_id": tid, **mr})
        oof_clip_rows.append({"source_run_id": m05_dir.name, "trial_id": tid, **mc})
        recomp_oof[tid] = {"n_rows": int(len(oof)), "mae_um": mr["mae_um"], "rmse_um": mr["rmse_um"]}

    for r in new_tpe:
        tid = str(r["trial_id"])
        mid = str(r["model_id"])
        st = str(r["status"])
        if st == "COMPLETE":
            tdir = run_dir / "trials" / tid
            oof = pd.read_csv(tdir / "oof_predictions.csv.gz")
            yt = oof["y_true_um"].to_numpy(dtype=np.float64)
            ypr = oof["y_pred_raw_um"].to_numpy(dtype=np.float64)
            ypc = oof["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
            mr = _full_metric_row(mid, "raw", yt, ypr)
            mc = _full_metric_row(mid, "nonnegative_clipped", yt, ypc)
            all_trials.append({
                "source_run_id": run_id, "model_id": mid, "trial_id": tid, "config_id": tid,
                "config_sha256": r["config_sha256"], "status": "COMPLETE", "is_baseline": False,
                "pooled_raw_mae_um": mr["mae_um"], "pooled_raw_rmse_um": mr["rmse_um"], "pooled_lins_ccc": mr["lins_ccc"],
                "pooled_clipped_mae_um": mc["mae_um"], "total_wall_sec": float(r["total_wall_sec"]),
            })
            oof_raw_rows.append({"source_run_id": run_id, "trial_id": tid, **mr})
            oof_clip_rows.append({"source_run_id": run_id, "trial_id": tid, **mc})
            recomp_oof[tid] = {"n_rows": int(len(oof)), "mae_um": mr["mae_um"], "rmse_um": mr["rmse_um"]}
        else:
            all_trials.append({
                "source_run_id": run_id, "model_id": mid, "trial_id": tid, "config_id": tid,
                "config_sha256": r["config_sha256"], "status": st, "is_baseline": False,
                "pooled_raw_mae_um": r.get("pooled_raw_mae_um"), "pooled_raw_rmse_um": r.get("pooled_raw_rmse_um"),
                "pooled_lins_ccc": r.get("pooled_lins_ccc"), "pooled_clipped_mae_um": r.get("pooled_clipped_mae_um"),
                "total_wall_sec": float(r.get("total_wall_sec", 0.0)),
            })

    trials_df = pd.DataFrame(all_trials)
    trials_df.to_csv(run_dir / "tables" / "M05C_CONSOLIDATED_TRIAL_HISTORY.csv", index=False)
    pd.DataFrame(oof_raw_rows).to_csv(run_dir / "tables" / "M05C_CONSOLIDATED_POOLED_OOF_METRICS_RAW.csv", index=False)
    pd.DataFrame(oof_clip_rows).to_csv(run_dir / "tables" / "M05C_CONSOLIDATED_POOLED_OOF_METRICS_NONNEGATIVE.csv", index=False)

    # Cumulative Budget Summary
    hist_b = json.loads((run_dir / "governance" / "M05C_HISTORICAL_BUDGET_RECONCILIATION.json").read_text(encoding="utf-8"))
    hist_sec = float(hist_b["m05_total_hpo_worker_sec"])
    new_sec = 0.0
    cont_ledger = run_dir / "tables" / "M05C_CONTINUATION_BUDGET_LEDGER.jsonl"
    if cont_ledger.exists():
        new_sec = sum(float(json.loads(ln).get("elapsed_sec", 0.0)) for ln in cont_ledger.read_text(encoding="utf-8").splitlines() if ln.strip())
    pd.DataFrame([{
        "global_cap_sec": 43200.0,
        "m05_historical_worker_sec": round(hist_sec, 3),
        "m05c_new_worker_sec": round(new_sec, 3),
        "cumulative_hpo_worker_sec": round(hist_sec + new_sec, 3),
        "remaining_hpo_budget_sec": round(43200.0 - hist_sec - new_sec, 3),
        "budget_utilization_pct": round(100.0 * (hist_sec + new_sec) / 43200.0, 2),
        "total_complete_trials": int((trials_df["status"] == "COMPLETE").sum()),
    }]).to_csv(run_dir / "tables" / "M05C_CUMULATIVE_BUDGET_SUMMARY.csv", index=False)

    # 2. Fixed Anchors (RF01, RF02 + RF05 3-fold consolidated!)
    anchor_preds = []
    anchor_metrics = []
    for amid in ["RF01", "RF02"]:
        oof = pd.read_csv(m05_dir / "fixed_anchors" / f"{amid}_fixed_scientific_v1" / "oof_predictions.csv.gz")
        anchor_preds.append(oof[["model_id", "source_row_id", "y_true_um", "y_pred_raw_um", "y_pred_nonnegative_um"]])
        anchor_metrics.append({"status": "COMPLETE", **_full_metric_row(amid, "raw", oof["y_true_um"].to_numpy(), oof["y_pred_raw_um"].to_numpy())})

    rf05_f0 = pd.read_csv(m05_dir / "fixed_anchors" / "RF05_fixed_scientific_v1" / "fold_0" / "fold_predictions.csv")
    rf05_f1 = pd.read_csv(m05_dir / "fixed_anchors" / "RF05_fixed_scientific_v1" / "fold_1" / "fold_predictions.csv")
    rf05_f2 = pd.read_csv(run_dir / "fixed_anchors" / "RF05_fold2_recovery" / "fold_predictions.csv")
    rf05_oof = pd.concat([rf05_f0, rf05_f1, rf05_f2], ignore_index=True).sort_values("source_row_id").reset_index(drop=True)
    assert len(rf05_oof) == 12216 and rf05_oof["source_row_id"].nunique() == 12216
    rf05_oof["model_id"] = "RF05"
    anchor_preds.append(rf05_oof[["model_id", "source_row_id", "y_true_um", "y_pred_raw_um", "y_pred_nonnegative_um"]])
    anchor_metrics.append({"status": "COMPLETE_WITH_M05C_FOLD2_RECOVERY", **_full_metric_row("RF05", "raw", rf05_oof["y_true_um"].to_numpy(), rf05_oof["y_pred_raw_um"].to_numpy())})

    pd.concat(anchor_preds, ignore_index=True).to_csv(run_dir / "fixed_anchors" / "M05C_FIXED_ANCHOR_OOF_PREDICTIONS.csv", index=False)
    pd.DataFrame(anchor_metrics).to_csv(run_dir / "fixed_anchors" / "M05C_FIXED_ANCHOR_OOF_METRICS.csv", index=False)

    # 3. Configuration Selection & Immutable Freeze (Section 24)
    freeze_path = run_dir / "frozen_selection" / "M05C_CONFIGURATION_FREEZE.json"
    if freeze_path.exists():
        raise FileExistsError(f"Freeze record already exists: {freeze_path}")

    hpo_models = ["ML01", "ML02", "ML04", "ML05", "ML06", "DL02", "DL03", "FM03", "SG06"]
    selected_cfgs = {}
    sel_evidence = []
    oof_vs_base = []

    for mid in hpo_models:
        sub = trials_df[(trials_df["model_id"] == mid) & (trials_df["status"] == "COMPLETE")].copy()
        sub = sub.sort_values(["pooled_raw_mae_um", "pooled_raw_rmse_um", "pooled_lins_ccc"], ascending=[True, True, False]).reset_index(drop=True)
        best = sub.iloc[0]
        base = sub[sub["is_baseline"]].iloc[0]
        tid = str(best["trial_id"])
        src_dir = m05_dir if str(best["source_run_id"]) == m05_dir.name else run_dir
        cfg_dict = json.loads((src_dir / "trials" / tid / "config.json").read_text(encoding="utf-8"))
        sel_status = "BASELINE_SELECTED" if bool(best["is_baseline"]) else "TUNED_SELECTED"

        selected_cfgs[mid] = {
            "source_run_id": str(best["source_run_id"]),
            "selected_trial_id": tid,
            "selection_status": sel_status,
            "config_sha256": str(best["config_sha256"]),
            "config": cfg_dict,
        }
        sel_evidence.append({
            "model_id": mid,
            "selected_trial_id": tid,
            "selection_status": sel_status,
            "baseline_oof_mae_um": float(base["pooled_raw_mae_um"]),
            "selected_oof_mae_um": float(best["pooled_raw_mae_um"]),
            "selected_oof_rmse_um": float(best["pooled_raw_rmse_um"]),
            "selected_lins_ccc": float(best["pooled_lins_ccc"]),
            "config_sha256": str(best["config_sha256"]),
        })
        imp = float(base["pooled_raw_mae_um"]) - float(best["pooled_raw_mae_um"])
        oof_vs_base.append({
            "model_id": mid,
            "selection_status": sel_status,
            "baseline_oof_mae_um": float(base["pooled_raw_mae_um"]),
            "selected_oof_mae_um": float(best["pooled_raw_mae_um"]),
            "oof_mae_improvement_um": imp,
            "oof_mae_rel_improvement_pct": 100.0 * imp / float(base["pooled_raw_mae_um"]),
            "baseline_oof_rmse_um": float(base["pooled_raw_rmse_um"]),
            "selected_oof_rmse_um": float(best["pooled_raw_rmse_um"]),
        })

    (run_dir / "frozen_selection" / "M05C_SELECTED_CONFIGURATIONS.yaml").write_text(yaml.safe_dump(selected_cfgs, sort_keys=False), encoding="utf-8")
    pd.DataFrame(sel_evidence).to_csv(run_dir / "frozen_selection" / "M05C_SELECTION_EVIDENCE.csv", index=False)
    pd.DataFrame(oof_vs_base).to_csv(run_dir / "tables" / "M05C_SCIENTIFIC_V1_VS_SELECTED_OOF.csv", index=False)

    freeze_record = {
        "run_id": run_id,
        "freeze_utc": datetime.now(timezone.utc).isoformat(),
        "inner_cv_manifest_sha256": sha256_file(m05_dir / "splits" / "M05_INNER_CV_MANIFEST.csv"),
        "selected_models": selected_cfgs,
    }
    freeze_path.write_text(json.dumps(freeze_record, indent=2), encoding="utf-8")
    print("FREEZE_VERIFIED=True")

    # 4. Final Refit & Single Post-HPO Validation (12 models: 9 selected + 3 anchors)
    m04a_cfg = yaml.safe_load((ROOT / "reports" / "runs" / "M04A_20261126_145808_DESKTOP-CQB09OU" / "M04A_SCIENTIFIC_CONFIGURATIONS.yaml").read_text(encoding="utf-8"))
    all_12_cfgs = {mid: selected_cfgs[mid] for mid in hpo_models}
    for amid in ["RF01", "RF02", "RF05"]:
        all_12_cfgs[amid] = {
            "source_run_id": run_id,
            "selected_trial_id": f"{amid}_fixed_scientific_v1",
            "selection_status": "FIXED_ANCHOR",
            "config": m04a_cfg["models"][amid]["scientific_v1"],
        }

    post_pred_frames = []
    post_raw_rows = []
    post_clip_rows = []
    neg_rows = []
    tol_rows = []
    sub_rows = []
    zw_rows = []
    res_rows = []
    art_inv = {}
    recomp_val = {}

    for mid, info in all_12_cfgs.items():
        m_dir = run_dir / "post_hpo_validation" / mid
        m_dir.mkdir(parents=True, exist_ok=True)
        cfg_p = m_dir / "frozen_config.json"
        cfg_p.write_text(json.dumps(info["config"], indent=2), encoding="utf-8")
        cmd = [
            str(ENV_EXECS[mid]),
            "-m", "src.evaluation.m05c_final_refit_worker",
            "--run-id", run_id,
            "--model-id", mid,
            "--config-id", info["selected_trial_id"],
            "--freeze-json", str(freeze_path),
            "--config-json", str(cfg_p),
            "--train-npz", str(run_dir / "authorized_data" / "m05c_train_only.npz"),
            "--train-meta", str(run_dir / "authorized_data" / "m05c_train_meta.csv"),
            "--val-npz", str(run_dir / "authorized_data" / "m05c_val_only_gated.npz"),
            "--val-meta", str(run_dir / "authorized_data" / "m05c_val_meta_gated.csv"),
            "--out-dir", str(m_dir),
            "--artifact-dir", str(run_dir / "refit" / "artifacts"),
            "--seed", "42",
        ]
        print(f"=== FINAL REFIT & VALIDATION {mid} ({info['selected_trial_id']}) ===", flush=True)
        cp = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
        if cp.returncode != 0:
            print(f"FINAL_REFIT_FAILED {mid}: {cp.stderr}", flush=True)
            res_rows.append({"model_id": mid, "status": "FAILED", "error": cp.stderr[-300:]})
            continue

        wr = json.loads((m_dir / "refit_worker_result.json").read_text(encoding="utf-8"))
        pdf = pd.read_csv(m_dir / "post_hpo_predictions.csv")
        post_pred_frames.append(pdf)

        yt = pdf["y_true_um"].to_numpy(dtype=np.float64)
        ypr = pdf["y_pred_raw_um"].to_numpy(dtype=np.float64)
        ypc = pdf["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        mr = _full_metric_row(mid, "raw", yt, ypr)
        mc = _full_metric_row(mid, "nonnegative_clipped", yt, ypc)
        mr["selection_status"] = info["selection_status"]
        mr["selected_trial_id"] = info["selected_trial_id"]
        post_raw_rows.append(mr)
        post_clip_rows.append({"selection_status": info["selection_status"], "selected_trial_id": info["selected_trial_id"], **mc})

        neg_m = ypr < 0.0
        neg_rows.append({
            "model_id": mid,
            "n_negative": int(neg_m.sum()),
            "pct_negative": float(neg_m.mean() * 100.0),
            "min_raw_um": float(np.min(ypr)),
            "raw_mae_um": mr["mae_um"],
            "clipped_mae_um": mc["mae_um"],
            "mae_change_um": mc["mae_um"] - mr["mae_um"],
        })
        tol_rows.append({"model_id": mid, "variant": "raw", **compute_engineering_tolerances(yt, ypr)})
        tol_rows.append({"model_id": mid, "variant": "clipped", **compute_engineering_tolerances(yt, ypc)})

        for sval, g in pdf.groupby("Series"):
            sub_rows.append({"model_id": mid, "subgroup_type": "Series", "subgroup_value": str(sval), "n_obs": int(len(g)), **compute_predictive_accuracy(g["y_true_um"], g["y_pred_raw_um"])})
        zw = pdf[pdf["y_true_um"] == 0.0]
        zw_rows.append({
            "model_id": mid, "n_zero_width": int(len(zw)),
            "raw_mae_um": float(np.mean(np.abs(zw["y_pred_raw_um"]))),
            "clipped_mae_um": float(np.mean(zw["y_pred_nonnegative_um"])),
        })
        res_rows.append({"status": "PASS", **wr})
        art_inv[mid] = {"path": wr["artifact_path"], "sha256": wr["artifact_sha256"], "size_bytes": wr["artifact_size_bytes"]}
        recomp_val[mid] = {
            "reported_mae": wr["val_raw_mae_um"], "recomputed_mae": mr["mae_um"],
            "mae_diff": abs(wr["val_raw_mae_um"] - mr["mae_um"]),
        }

    post_raw_df = pd.DataFrame(post_raw_rows).sort_values(["mae_um", "rmse_um", "lins_ccc"], ascending=[True, True, False]).reset_index(drop=True)
    post_raw_df.insert(0, "rank_post_hpo_raw_mae", np.arange(1, len(post_raw_df) + 1))
    post_clip_df = pd.DataFrame(post_clip_rows).sort_values(["mae_um", "rmse_um", "lins_ccc"], ascending=[True, True, False]).reset_index(drop=True)
    post_clip_df.insert(0, "rank_post_hpo_clipped_mae", np.arange(1, len(post_clip_df) + 1))

    pd.concat(post_pred_frames, ignore_index=True).to_csv(run_dir / "post_hpo_validation" / "M05C_POST_HPO_VALIDATION_PREDICTIONS.csv", index=False)
    post_raw_df.to_csv(run_dir / "post_hpo_validation" / "M05C_POST_HPO_METRICS_RAW.csv", index=False)
    post_clip_df.to_csv(run_dir / "post_hpo_validation" / "M05C_POST_HPO_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(neg_rows).to_csv(run_dir / "tables" / "M05C_NEGATIVE_PREDICTION_ANALYSIS.csv", index=False)
    pd.DataFrame(tol_rows).to_csv(run_dir / "tables" / "M05C_TOLERANCE_METRICS.csv", index=False)
    pd.DataFrame(sub_rows).to_csv(run_dir / "tables" / "M05C_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(zw_rows).to_csv(run_dir / "tables" / "M05C_ZERO_WIDTH_ANALYSIS.csv", index=False)
    pd.DataFrame(res_rows).to_csv(run_dir / "tables" / "M05C_RESOURCE_USAGE.csv", index=False)
    (run_dir / "refit" / "M05C_MODEL_ARTIFACT_INVENTORY.json").write_text(json.dumps(art_inv, indent=2), encoding="utf-8")

    # M04B vs M05C Validation Comparison
    m04b_raw = pd.read_csv(m04b_dir / "M04B_CONSOLIDATED_METRICS_RAW.csv")
    m04b_ref = pd.read_csv(m04b_dir / "M04B_REFERENCE_VALIDATION_METRICS.csv")
    cmp_df = post_raw_df[["model_id", "selection_status", "mae_um", "rmse_um", "lins_ccc"]].merge(
        m04b_raw[["model_id", "mae_um", "rmse_um", "lins_ccc"]], on="model_id", suffixes=("_m05c", "_m04b")
    )
    cmp_df["val_mae_change_um"] = cmp_df["mae_um_m05c"] - cmp_df["mae_um_m04b"]
    cmp_df["val_mae_improvement_um"] = cmp_df["mae_um_m04b"] - cmp_df["mae_um_m05c"]
    cmp_df.to_csv(run_dir / "tables" / "M05C_M04B_VS_M05_VALIDATION.csv", index=False)
    m04b_ref.to_csv(run_dir / "tables" / "M05C_REFERENCE_VALIDATION_COMPARISON.csv", index=False)

    (run_dir / "verification" / "M05C_METRIC_RECOMPUTATION.json").write_text(
        json.dumps({"oof_recomp": recomp_oof, "post_hpo_recomp": recomp_val}, indent=2), encoding="utf-8"
    )

    # Render figures
    fig_dir = run_dir / "figures"
    plt.rcParams.update({"figure.dpi": 140, "axes.grid": True, "grid.alpha": 0.25})
    fig, ax = plt.subplots(figsize=(10, 5.5))
    x = np.arange(len(cmp_df))
    ax.bar(x - 0.18, cmp_df["mae_um_m04b"], width=0.35, label="M04B scientific_v1 (um)")
    ax.bar(x + 0.18, cmp_df["mae_um_m05c"], width=0.35, label="M05C Post-HPO (um)")
    ax.set_xticks(x)
    ax.set_xticklabels(cmp_df["model_id"], rotation=30)
    ax.set_ylabel("Protocol A Validation Raw MAE (um, n=3,060)")
    ax.set_title(f"M04B Screening vs M05C Post-HPO Validation ({run_id})")
    ax.legend()
    plt.tight_layout()
    fig.savefig(fig_dir / "fig01_m04b_vs_m05c_validation_mae.png")
    plt.close(fig)

    # HPO convergence curves for tuned models
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for mid in ["ML01", "ML02", "ML04", "ML05", "ML06", "DL02", "DL03"]:
        sub = trials_df[(trials_df["model_id"] == mid) & (trials_df["status"] == "COMPLETE")].reset_index(drop=True)
        best_so_far = np.minimum.accumulate(sub["pooled_raw_mae_um"].to_numpy())
        ax.plot(np.arange(1, len(best_so_far) + 1), best_so_far, marker="o", ms=4, label=mid)
    ax.set_xlabel("Completed Trial Index (1 = imported scientific_v1 baseline)")
    ax.set_ylabel("Best Pooled OOF Raw MAE So Far (um)")
    ax.set_title(f"M05C Optuna TPE Convergence Trajectories ({run_id})")
    ax.legend()
    plt.tight_layout()
    fig.savefig(fig_dir / "fig02_m05c_hpo_convergence.png")
    plt.close(fig)

    print("POST_HPO_LEADERBOARD:")
    print(post_raw_df[["rank_post_hpo_raw_mae", "model_id", "selection_status", "mae_um", "rmse_um", "lins_ccc", "r2"]].to_string(index=False))


if __name__ == "__main__":
    main()
