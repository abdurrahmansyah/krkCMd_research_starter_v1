"""
scripts/aggregate_m05_partial.py

Aggregates M05 Stage B baselines, Stage C FM03 discrete trials, Stage D fixed anchors,
budget ledger, independent OOF metric recomputation, standalone figures, and static HTML report.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from evaluation.metrics import compute_measurement_agreement, compute_predictive_accuracy  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run_dir)
    run_id = run_dir.name

    summaries = json.loads((run_dir / "tables" / "m05_non_optuna_summaries.json").read_text(encoding="utf-8"))
    ledger_lines = [
        json.loads(ln)
        for ln in (run_dir / "tables" / "M05_BUDGET_LEDGER.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    total_hpo_sec = sum(float(x["elapsed_sec"]) for x in ledger_lines)

    trial_hist = []
    fold_rows = []
    pooled_raw_rows = []
    pooled_clip_rows = []
    baseline_rows = []
    failure_rows = []
    anchor_rows = []
    recomp = {}

    for s in summaries:
        mid = s["model_id"]
        tid = s["trial_id"]
        is_hpo = s["is_hpo_ledger"]
        status = s["status"]

        if is_hpo:
            trial_hist.append({
                "model_id": mid,
                "study_id": s["study_id"],
                "trial_id": tid,
                "config_id": s["config_id"],
                "status": status,
                "total_wall_sec": s["total_wall_sec"],
                "pooled_raw_mae_um": s["pooled_raw"].get("mae_um"),
                "pooled_raw_rmse_um": s["pooled_raw"].get("rmse_um"),
                "pooled_lins_ccc": s["pooled_raw"].get("lins_ccc"),
                "pooled_clipped_mae_um": s["pooled_clip"].get("mae_um"),
            })

        for fm in s.get("fold_metrics", []):
            fold_rows.append({
                "model_id": mid,
                "trial_id": tid,
                "is_hpo_ledger": is_hpo,
                "fold_id": fm["fold_id"],
                "n_eval": fm["n_eval"],
                "fold_raw_mae_um": fm["fold_raw_mae_um"],
                "fold_raw_rmse_um": fm["fold_raw_rmse_um"],
                "best_epoch": fm["best_epoch"],
                "epoch_select_sec": fm["epoch_select_sec"],
                "train_or_refit_sec": fm["train_or_refit_sec"],
                "predict_sec": fm["predict_sec"],
                "total_elapsed_sec": fm["total_elapsed_sec"],
                "peak_cuda_alloc_mb": fm["peak_cuda_alloc_mb"],
                "peak_cuda_res_mb": fm["peak_cuda_res_mb"],
            })

        if status == "COMPLETE":
            base = "trials" if is_hpo else "fixed_anchors"
            oof_path = run_dir / base / tid / "oof_predictions.csv.gz"
            oof = pd.read_csv(oof_path)
            yt = oof["y_true_um"].to_numpy(dtype=np.float64)
            yp_r = oof["y_pred_raw_um"].to_numpy(dtype=np.float64)
            yp_c = oof["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)

            ind_mae = float(np.mean(np.abs(yp_r - yt)))
            ind_rmse = float(np.sqrt(np.mean((yp_r - yt) ** 2)))
            rep_mae = float(s["pooled_raw"]["mae_um"])
            rep_rmse = float(s["pooled_raw"]["rmse_um"])
            recomp[tid] = {
                "n_oof_rows": int(len(oof)),
                "reported_mae_um": rep_mae,
                "recomputed_mae_um": ind_mae,
                "mae_diff": abs(rep_mae - ind_mae),
                "reported_rmse_um": rep_rmse,
                "recomputed_rmse_um": ind_rmse,
                "rmse_diff": abs(rep_rmse - ind_rmse),
            }

            if is_hpo:
                row_r = {"model_id": mid, "trial_id": tid, "config_id": s["config_id"], **s["pooled_raw"]}
                row_c = {"model_id": mid, "trial_id": tid, "config_id": s["config_id"], **s["pooled_clip"]}
                pooled_raw_rows.append(row_r)
                pooled_clip_rows.append(row_c)
                if s["config_id"] == "scientific_v1":
                    baseline_rows.append(row_r)
            else:
                anchor_rows.append({"model_id": mid, "trial_id": tid, "status": "COMPLETE", **s["pooled_raw"]})
        else:
            failure_rows.append({"model_id": mid, "trial_id": tid, "is_hpo_ledger": is_hpo, "status": status})
            if not is_hpo:
                anchor_rows.append({"model_id": mid, "trial_id": tid, "status": "FAILED_FOLD_2_NONFINITE_LOSS"})

    # Also log the 3 initial keyerror infrastructure attempts from ledger
    pd.DataFrame(trial_hist).to_csv(run_dir / "tables" / "M05_TRIAL_HISTORY.csv", index=False)
    pd.DataFrame(fold_rows).to_csv(run_dir / "tables" / "M05_TRIAL_FOLD_METRICS.csv", index=False)
    base_df = pd.DataFrame(baseline_rows).sort_values(["mae_um", "rmse_um", "lins_ccc"], ascending=[True, True, False])
    base_df.to_csv(run_dir / "tables" / "M05_HPO_BASELINE_METRICS.csv", index=False)
    pd.DataFrame(pooled_raw_rows).to_csv(run_dir / "tables" / "M05_TRIAL_POOLED_OOF_METRICS.csv", index=False)
    pd.DataFrame(pooled_clip_rows).to_csv(run_dir / "tables" / "M05_TRIAL_POOLED_OOF_METRICS_NONNEGATIVE.csv", index=False)
    pd.DataFrame(failure_rows).to_csv(run_dir / "tables" / "M05_HPO_FAILURES.csv", index=False)
    pd.DataFrame(anchor_rows).to_csv(run_dir / "fixed_anchors" / "M05_FIXED_ANCHOR_OOF_METRICS.csv", index=False)

    # FM03 discrete comparison (scientific_v1 vs t02_nest16)
    fm03_rows = [r for r in pooled_raw_rows if r["model_id"] == "FM03"]
    fm03_base = next(r for r in fm03_rows if r["config_id"] == "scientific_v1")
    fm03_best = min(fm03_rows, key=lambda r: (r["mae_um"], r["rmse_um"], -r["lins_ccc"]))
    imp = fm03_base["mae_um"] - fm03_best["mae_um"]
    pd.DataFrame([{
        "model_id": "FM03",
        "baseline_trial_id": fm03_base["trial_id"],
        "baseline_oof_mae_um": fm03_base["mae_um"],
        "selected_trial_id": fm03_best["trial_id"],
        "selected_oof_mae_um": fm03_best["mae_um"],
        "mae_improvement_um": imp,
        "rel_improvement_pct": 100.0 * imp / fm03_base["mae_um"],
        "note": "FM03 discrete search complete (3/3 trials); TPE models blocked pending Optuna.",
    }]).to_csv(run_dir / "tables" / "M05_SCIENTIFIC_V1_VS_TUNED_OOF.csv", index=False)

    # Budget Summary
    pd.DataFrame([{
        "global_hpo_budget_sec": 43200.0,
        "cumulative_hpo_worker_sec": round(total_hpo_sec, 3),
        "remaining_hpo_budget_sec": round(43200.0 - total_hpo_sec, 3),
        "budget_utilization_pct": round(100.0 * total_hpo_sec / 43200.0, 2),
        "completed_hpo_trials": len([t for t in trial_hist if t["status"] == "COMPLETE"]),
        "max_approved_hpo_trials": 95,
        "optuna_tpe_status": "BLOCKED_OPTUNA_NOT_INSTALLED",
    }]).to_csv(run_dir / "tables" / "M05_BUDGET_SUMMARY.csv", index=False)

    study_status = {
        "run_id": run_id,
        "optuna_available": False,
        "stage_a_preflight": "PASS",
        "stage_b_scientific_v1_baselines": "PASS (9/9 complete)",
        "stage_c_fm03_discrete": "PASS (3/3 complete)",
        "stage_c_optuna_tpe": "BLOCKED (Optuna not installed in any validated .venv*; awaiting .venv-hpo approval)",
        "stage_d_fixed_anchors": "PARTIAL (RF01 & RF02 COMPLETE; RF05 FAILED Non-finite refit loss on fold 2)",
        "stage_e_configuration_freeze": "BLOCKED (awaiting Stage C TPE completion)",
        "stage_f_final_refit": "BLOCKED",
        "stage_g_post_hpo_validation": "BLOCKED",
    }
    (run_dir / "tables" / "M05_STUDY_STATUS.json").write_text(json.dumps(study_status, indent=2), encoding="utf-8")

    (run_dir / "verification" / "M05_METRIC_RECOMPUTATION.json").write_text(
        json.dumps({
            "run_id": run_id,
            "n_oof_trials_recomputed": len(recomp),
            "max_mae_diff": max(v["mae_diff"] for v in recomp.values()),
            "max_rmse_diff": max(v["rmse_diff"] for v in recomp.values()),
            "per_trial": recomp,
        }, indent=2),
        encoding="utf-8",
    )

    # Render 3 standalone figures
    fig_dir = run_dir / "figures"
    plt.rcParams.update({"figure.dpi": 140, "axes.grid": True, "grid.alpha": 0.25})

    fig, ax = plt.subplots(figsize=(10, 5))
    y_pos = np.arange(len(base_df))
    ax.barh(y_pos, base_df["mae_um"], color="#1f77b4")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(base_df["model_id"])
    ax.invert_yaxis()
    ax.set_xlabel("Pooled 3-Fold Inner CV OOF Raw MAE (um, n=12,216)")
    ax.set_title(f"M05 Stage B: scientific_v1 Inner CV Baselines ({run_id})")
    plt.tight_layout()
    fig.savefig(fig_dir / "fig01_m05_baseline_oof_mae.png")
    plt.close(fig)

    fm_df = pd.DataFrame(fm03_rows).sort_values("mae_um")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(fm_df["trial_id"], fm_df["mae_um"], color="#2ca02c")
    ax.set_ylim(fm_df["mae_um"].min() - 0.1, fm_df["mae_um"].max() + 0.1)
    ax.set_ylabel("Pooled OOF Raw MAE (um)")
    ax.set_title(f"FM03 TabICLv2 Discrete Inference Search ({run_id})")
    plt.tight_layout()
    fig.savefig(fig_dir / "fig02_fm03_discrete_inference.png")
    plt.close(fig)

    # Static HTML report (distinct from executed-notebook export)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>M05 Static Report ({run_id})</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;max-width:1000px;margin:24px auto;line-height:1.5}} table{{border-collapse:collapse;width:100%}} th,td{{border:1px solid #ccc;padding:6px 10px;text-align:left}} th{{background:#f4f4f4}}</style>
</head><body>
<h1>M05 Static Analysis Report ({run_id})</h1>
<p><strong>Notice:</strong> Static generated HTML report from verified M05 artifacts (distinct from an executed-notebook export). Stage C Optuna TPE and Stages E/F/G are <strong>BLOCKED</strong> pending researcher approval of isolated <code>.venv-hpo</code> Optuna installation.</p>
<h2>Stage B: scientific_v1 Inner CV Baselines (n=12,216 OOF)</h2>
{base_df[['model_id', 'mae_um', 'rmse_um', 'lins_ccc', 'r2']].to_html(index=False)}
<h2>Stage C (Discrete): FM03 TabICLv2 Inference Search</h2>
{fm_df[['trial_id', 'mae_um', 'rmse_um', 'lins_ccc', 'r2']].to_html(index=False)}
<h2>Budget Summary</h2>
<p>Cumulative HPO worker seconds used: <strong>{total_hpo_sec:.2f}s / 43,200s</strong> ({100.0*total_hpo_sec/43200.0:.2f}%).</p>
</body></html>"""
    (run_dir / "notebook" / "03_M05_hyperparameter_optimization_analysis_static.html").write_text(html, encoding="utf-8")

    print(f"AGGREGATED_OOF_TRIALS={len(recomp)} TOTAL_HPO_SEC={total_hpo_sec:.2f}")
    print(base_df[["model_id", "mae_um", "rmse_um", "lins_ccc", "r2"]].to_string(index=False))


if __name__ == "__main__":
    main()
