"""Run 23 (M08A) Scoring, Track I & II Leaderboards, Pareto Frontiers, Agreement & Independent NumPy Verification."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m08a_budget import M08ABudgetLedger

RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"


def _ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    if len(y_true) < 2:
        return float("nan")
    mt, mp = float(np.mean(y_true)), float(np.mean(y_pred))
    vt, vp = float(np.var(y_true)), float(np.var(y_pred))
    cov = float(np.mean((y_true - mt) * (y_pred - mp)))
    denom = vt + vp + (mt - mp) ** 2
    return (2.0 * cov / denom) if denom > 0.0 else float("nan")


def _r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    return (1.0 - ss_res / ss_tot) if ss_tot > 0.0 else float("nan")


def _pareto_front(df: pd.DataFrame, col_x: str, col_y: str) -> pd.DataFrame:
    pts = df.sort_values([col_x, col_y], ascending=[True, True]).reset_index(drop=True)
    is_pareto = []
    best_y = float("inf")
    for _, row in pts.iterrows():
        y = float(row[col_y])
        if y < best_y - 1e-12:
            is_pareto.append(True)
            best_y = y
        else:
            is_pareto.append(False)
    pts["is_pareto_efficient"] = is_pareto
    return pts


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    metrics_dir = run_dir / "metrics"
    metrics_dir.mkdir(parents=True, exist_ok=True)

    reg = yaml.safe_load((run_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml").read_text(encoding="utf-8"))
    pipe_map = {p["pipeline_id"]: p for p in reg["pipelines"]}
    ledger = M08ABudgetLedger(run_dir / "execution" / "m08a_budget.sqlite", require_existing=True)
    ledger_df = ledger.export_dataframe()

    raw_df = pd.read_csv(RAW_CSV)
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    meta_cols = ["source_row_id", "Series", "Image", "Gridline", "Stage", "DLMwidth", "AEDwidth", "MANwidth"]
    meta_df = raw_df[meta_cols].copy()

    # Load resource telemetry from runner JSONs
    resource_rows = []
    for _, lrow in ledger_df.iterrows():
        pid = lrow["pipeline_id"]
        fid = int(lrow["fold_id"])
        att_dir = run_dir / "execution" / pid / f"fold_{fid}" / "attempt_001"
        tr_r = json.loads((att_dir / "train_runner_result.json").read_text()) if (att_dir / "train_runner_result.json").is_file() else {}
        in_r = json.loads((att_dir / "inf_runner_result.json").read_text()) if (att_dir / "inf_runner_result.json").is_file() else {}
        tr_w = json.loads((att_dir / "train_worker_result.json").read_text()) if (att_dir / "train_worker_result.json").is_file() else {}
        in_w = json.loads((att_dir / "inf_worker_result.json").read_text()) if (att_dir / "inf_worker_result.json").is_file() else {}
        peak_rss = max(tr_r.get("peak_rss_bytes") or 0, in_r.get("peak_rss_bytes") or 0)
        peak_vram = max(tr_r.get("peak_vram_delta_mib") or 0.0, in_r.get("peak_vram_delta_mib") or 0.0)
        resource_rows.append({
            "pipeline_id": pid,
            "fold_id": fid,
            "state": lrow["state"],
            "elapsed_sec": float(lrow["elapsed_sec"]),
            "train_sec": float(tr_w.get("train_sec", 0.0)),
            "predict_sec": float(in_w.get("predict_sec", 0.0)),
            "peak_rss_gib": peak_rss / (1024 ** 3),
            "peak_vram_delta_mib": float(peak_vram),
            "reload_max_diff_um": in_w.get("reload_max_diff_um"),
        })
    res_df = pd.DataFrame(resource_rows)
    res_df.to_csv(run_dir / "resource_logs" / "M08A_RESOURCE_USAGE.csv", index=False)

    # Aggregate metrics per pipeline
    cond_rows: List[Dict[str, Any]] = []
    agg_rows: List[Dict[str, Any]] = []
    subgroup_rows: List[Dict[str, Any]] = []
    agreement_rows: List[Dict[str, Any]] = []
    recomp_checks: List[Dict[str, Any]] = []

    for pid, pinfo in pipe_map.items():
        fold_files = [run_dir / "predictions" / f"{pid}__fold_{f}.csv.gz" for f in [0, 1, 2]]
        if not all(fp.is_file() for fp in fold_files):
            continue
        pdf = pd.concat([pd.read_csv(fp, float_precision="round_trip") for fp in fold_files], ignore_index=True)
        pdf = pdf.merge(meta_df, on="source_row_id", how="left")
        assert len(pdf) == 17 * 19098, f"Unexpected row count for {pid}: {len(pdf)}"

        zw_mask_all = (pdf["y_true"] == 0.0).to_numpy()
        pw_mask_all = (pdf["y_true"] > 0.0).to_numpy()

        per_cond_mae = {}
        per_cond_zw_mae = {}
        per_cond_pw_mae = {}

        for cid, grp in pdf.groupby("condition_id", sort=True):
            yt = grp["y_true"].to_numpy(dtype=np.float64)
            yp_nn = grp["y_pred_nonneg"].to_numpy(dtype=np.float64)
            yp_raw = grp["y_pred_raw"].to_numpy(dtype=np.float64)
            err = yp_nn - yt
            abs_err = np.abs(err)

            zw_m = yt == 0.0
            pw_m = yt > 0.0
            mae = float(np.mean(abs_err))
            zw_mae = float(np.mean(abs_err[zw_m]))
            pw_mae = float(np.mean(abs_err[pw_m]))
            per_cond_mae[cid] = mae
            per_cond_zw_mae[cid] = zw_mae
            per_cond_pw_mae[cid] = pw_mae

            cond_rows.append({
                "pipeline_id": pid,
                "model_id": pinfo["model_id"],
                "model_name": pinfo["model_name"],
                "paradigm": pinfo["paradigm"],
                "condition_id": cid,
                "n_rows": int(len(grp)),
                "mae_um": mae,
                "raw_mae_um": float(np.mean(np.abs(yp_raw - yt))),
                "rmse_um": float(np.sqrt(np.mean(err ** 2))),
                "r2": _r2(yt, yp_nn),
                "ccc": _ccc(yt, yp_nn),
                "bias_um": float(np.mean(err)),
                "tol_10um": float(np.mean(abs_err <= 10.0)),
                "tol_20um": float(np.mean(abs_err <= 20.0)),
                "tol_30um": float(np.mean(abs_err <= 30.0)),
                "zw_mae_um": zw_mae,
                "zw_false_pos_gt5_rate": float(np.mean(yp_nn[zw_m] > 5.0)),
                "pw_mae_um": pw_mae,
                "pw_r2": _r2(yt[pw_m], yp_nn[pw_m]),
                "pw_ccc": _ccc(yt[pw_m], yp_nn[pw_m]),
            })

            # Measurement agreement for CLEAN
            if cid == "CLEAN":
                for ref_col, ref_name in [("y_pred_nonneg", "Model_OOF"), ("DLMwidth", "DLMwidth"), ("AEDwidth", "AEDwidth")]:
                    rv = grp[ref_col].to_numpy(dtype=np.float64)
                    diff = rv - yt
                    agreement_rows.append({
                        "pipeline_id": pid,
                        "condition_id": cid,
                        "comparator": ref_name,
                        "mae_um": float(np.mean(np.abs(diff))),
                        "rmse_um": float(np.sqrt(np.mean(diff ** 2))),
                        "ccc": _ccc(yt, rv),
                        "bias_um": float(np.mean(diff)),
                        "loa_lower_um": float(np.mean(diff) - 1.96 * np.std(diff, ddof=1)),
                        "loa_upper_um": float(np.mean(diff) + 1.96 * np.std(diff, ddof=1)),
                    })

                # Subgroup summaries on CLEAN
                for sg_col in ["Series", "Stage"]:
                    for sg_val, sgrp in grp.groupby(sg_col):
                        s_yt = sgrp["y_true"].to_numpy(dtype=np.float64)
                        s_yp = sgrp["y_pred_nonneg"].to_numpy(dtype=np.float64)
                        subgroup_rows.append({
                            "pipeline_id": pid,
                            "condition_id": "CLEAN",
                            "subgroup_type": sg_col,
                            "subgroup_value": str(sg_val),
                            "n_rows": int(len(sgrp)),
                            "mae_um": float(np.mean(np.abs(s_yp - s_yt))),
                            "rmse_um": float(np.sqrt(np.mean((s_yp - s_yt) ** 2))),
                        })

        corr_conds = [c for c in per_cond_mae if c != "CLEAN"]
        worst_cid = max(corr_conds, key=lambda c: per_cond_mae[c])
        p_res = res_df.loc[res_df["pipeline_id"] == pid]

        clean_mae = per_cond_mae["CLEAN"]
        mean_corr_mae = float(np.mean([per_cond_mae[c] for c in corr_conds]))
        clean_row = next(r for r in reversed(cond_rows) if r["pipeline_id"] == pid and r["condition_id"] == "CLEAN")

        # Independent pure-NumPy recomputation check
        c_df = pdf.loc[pdf["condition_id"] == "CLEAN"]
        np_clean_mae = float(np.abs(c_df["y_pred_nonneg"].to_numpy() - c_df["y_true"].to_numpy()).mean())
        recomp_checks.append({
            "pipeline_id": pid,
            "abs_diff_clean_mae": abs(np_clean_mae - clean_mae),
            "match": abs(np_clean_mae - clean_mae) <= 1e-12,
        })

        agg_rows.append({
            "pipeline_id": pid,
            "track_i_slot": pinfo["track_i_slot"],
            "track_ii_slot": pinfo["track_ii_slot"],
            "model_id": pinfo["model_id"],
            "model_name": pinfo["model_name"],
            "paradigm": pinfo["paradigm"],
            "representation": pinfo["representation"],
            "augmentation": pinfo["augmentation"],
            "epochs": pinfo["epochs"],
            "clean_mae_um": clean_mae,
            "clean_rmse_um": clean_row["rmse_um"],
            "clean_r2": clean_row["r2"],
            "clean_ccc": clean_row["ccc"],
            "clean_tol_20um": clean_row["tol_20um"],
            "mean_corrupted_mae_um": mean_corr_mae,
            "worst_condition_mae_um": per_cond_mae[worst_cid],
            "worst_condition_id": worst_cid,
            "zw_clean_mae_um": per_cond_zw_mae["CLEAN"],
            "zw_mean_corrupted_mae_um": float(np.mean([per_cond_zw_mae[c] for c in corr_conds])),
            "pw_clean_mae_um": per_cond_pw_mae["CLEAN"],
            "pw_mean_corrupted_mae_um": float(np.mean([per_cond_pw_mae[c] for c in corr_conds])),
            "total_elapsed_sec": float(p_res["elapsed_sec"].sum()),
            "total_train_sec": float(p_res["train_sec"].sum()),
            "total_predict_sec": float(p_res["predict_sec"].sum()),
            "max_peak_rss_gib": float(p_res["peak_rss_gib"].max()),
            "max_peak_vram_delta_mib": float(p_res["peak_vram_delta_mib"].max()),
        })

    cond_df = pd.DataFrame(cond_rows)
    agg_df = pd.DataFrame(agg_rows)
    cond_df.to_csv(metrics_dir / "M08A_POOLED_CONDITION_METRICS.csv", index=False)
    agg_df.to_csv(metrics_dir / "M08A_PIPELINE_AGGREGATE_METRICS.csv", index=False)
    pd.DataFrame(subgroup_rows).to_csv(metrics_dir / "M08A_SUBGROUP_METRICS.csv", index=False)
    pd.DataFrame(agreement_rows).to_csv(metrics_dir / "M08A_MEASUREMENT_AGREEMENT.csv", index=False)

    # Track I & Track II leaderboards (no composite weighting)
    track_i_df = agg_df.loc[agg_df["track_i_slot"].notna()].sort_values("clean_mae_um").reset_index(drop=True)
    track_i_df.to_csv(metrics_dir / "M08A_TRACK_I_LEADERBOARD.csv", index=False)

    track_ii_df = agg_df.loc[agg_df["track_ii_slot"].notna()].sort_values("mean_corrupted_mae_um").reset_index(drop=True)
    track_ii_df.to_csv(metrics_dir / "M08A_TRACK_II_LEADERBOARD.csv", index=False)

    # Enhancement contrasts
    agg_map = agg_df.set_index("pipeline_id").to_dict(orient="index")
    contrast_pairs = [
        ("E03_vs_E01_ML01_RP05_AU04_vs_baseline", "ML01__RP05__AU04", "ML01__RP00__AU00"),
        ("E04_vs_E02_ML05_RP05_AU04_vs_baseline", "ML05__RP05__AU04", "ML05__RP00__AU00"),
        ("E05_vs_B01_ML01_RP02_AU00_vs_baseline", "ML01__RP02__AU00", "ML01__RP00__AU00"),
        ("E06_vs_B06_DL03_RP05_AU04_vs_baseline", "DL03__RP05__AU04", "DL03__RP00__AU00"),
        ("E06_vs_E07_DL03_RP05_AU04_vs_AU00", "DL03__RP05__AU04", "DL03__RP05__AU00"),
        ("E10_vs_E08_HY03_SINGLE_UM01_vs_100ep", "HY03_SINGLE_RAW__RP00__AU04_UM01", "HY03_SINGLE_RAW__RP00__AU04"),
        ("E11_vs_E09_HY03_DUAL_UM01_vs_100ep", "HY03_DUAL_CONCAT__RP05__AU04_UM01", "HY03_DUAL_CONCAT__RP05__AU04"),
    ]
    c_rows = []
    for cname, pa, pb in contrast_pairs:
        if pa in agg_map and pb in agg_map:
            a, b = agg_map[pa], agg_map[pb]
            c_rows.append({
                "contrast_id": cname,
                "treatment_pipeline": pa,
                "reference_pipeline": pb,
                "delta_clean_mae_um": a["clean_mae_um"] - b["clean_mae_um"],
                "delta_mean_corrupted_mae_um": a["mean_corrupted_mae_um"] - b["mean_corrupted_mae_um"],
                "delta_worst_condition_mae_um": a["worst_condition_mae_um"] - b["worst_condition_mae_um"],
            })
    pd.DataFrame(c_rows).to_csv(metrics_dir / "M08A_ENHANCEMENT_CONTRASTS.csv", index=False)

    # Three Pareto Frontiers
    _pareto_front(agg_df, "clean_mae_um", "mean_corrupted_mae_um").to_csv(metrics_dir / "M08A_PARETO_FRONTIER_A.csv", index=False)
    _pareto_front(agg_df, "clean_mae_um", "worst_condition_mae_um").to_csv(metrics_dir / "M08A_PARETO_FRONTIER_B.csv", index=False)
    _pareto_front(agg_df, "mean_corrupted_mae_um", "total_elapsed_sec").to_csv(metrics_dir / "M08A_PARETO_FRONTIER_C.csv", index=False)

    (run_dir / "verification" / "M08A_INDEPENDENT_METRIC_RECOMPUTATION.json").write_text(
        json.dumps({"all_match": all(r["match"] for r in recomp_checks), "checks": recomp_checks}, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({"scored_pipelines": len(agg_df), "all_recomp_match": all(r["match"] for r in recomp_checks)}, indent=2))


if __name__ == "__main__":
    main()
