"""M09 Portable Consolidated Analysis & Saved-Draw Replay Library (ANALYSIS_ONLY)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from src.evaluation.m08c_cluster_statistics import (
    ENDPOINT_IDS,
    evaluate_endpoints_from_multiplicity,
)
from src.evaluation.m08c_intervals import compute_intervals


def find_repo_root(start: Path | None = None) -> Path:
    cur = (start or Path.cwd()).resolve()
    for p in [cur, *cur.parents]:
        if (p / "AGENT.md").exists() and (p / "configs" / "model_registry.yaml").exists():
            return p
    raise FileNotFoundError("Could not locate krkCMd repository root containing AGENT.md")


def lins_ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    yt = np.asarray(y_true, dtype=np.float64)
    yp = np.asarray(y_pred, dtype=np.float64)
    mt, mp = yt.mean(), yp.mean()
    vt, vp = yt.var(ddof=0), yp.var(ddof=0)
    cov = np.mean((yt - mt) * (yp - mp))
    denom = vt + vp + (mt - mp) ** 2
    return float((2.0 * cov) / denom) if denom > 0 else 0.0


def load_and_verify_predictions(
    files: list[Path],
    man_target: pd.Series,
    expected_conditions: set[str],
    expected_rows_total: int | None = None,
) -> pd.DataFrame:
    parts = []
    for f in files:
        df = pd.read_csv(f)
        cc = "condition" if "condition" in df.columns else "condition_id"
        tc = "y_true_um" if "y_true_um" in df.columns else "y_true"
        pc = "y_pred_raw_um" if "y_pred_raw_um" in df.columns else "y_pred_raw"
        nc = "y_pred_nonnegative_um" if "y_pred_nonnegative_um" in df.columns else ("y_pred_nonneg" if "y_pred_nonneg" in df.columns else None)
        sub = df[[cc, "source_row_id", tc, pc]].rename(columns={cc: "condition_id", tc: "y_true_um", pc: "y_pred_raw_um"})
        sub["y_pred_nonnegative_um"] = df[nc].to_numpy(dtype=np.float64) if nc else np.clip(sub["y_pred_raw_um"].to_numpy(dtype=np.float64), 0.0, None)
        parts.append(sub)
    out = pd.concat(parts, ignore_index=True)
    if out.duplicated(subset=["condition_id", "source_row_id"]).any():
        raise ValueError("Duplicate (condition_id, source_row_id) prediction key detected.")
    if set(out["condition_id"].unique()) != expected_conditions:
        raise ValueError(f"Condition mismatch: {set(out['condition_id'].unique())} != {expected_conditions}")
    if expected_rows_total is not None and len(out) != expected_rows_total:
        raise ValueError(f"Row count mismatch: {len(out)} != {expected_rows_total}")
    if not np.all(np.isfinite(out["y_pred_raw_um"].to_numpy())):
        raise FloatingPointError("Non-finite y_pred_raw_um detected.")
    exp_t = man_target.loc[out["source_row_id"].to_numpy()].to_numpy()
    if not np.allclose(out["y_true_um"].to_numpy(), exp_t, rtol=0.0, atol=1e-6):
        raise ValueError("Target y_true_um does not match original MANwidth.")
    return out


def compute_pareto_efficient(df: pd.DataFrame, x_col: str, y_col: str) -> pd.Series:
    vals = df[[x_col, y_col]].to_numpy(dtype=np.float64)
    eff = np.ones(len(df), dtype=bool)
    for i in range(len(df)):
        for j in range(len(df)):
            if i != j and vals[j, 0] <= vals[i, 0] and vals[j, 1] <= vals[i, 1] and (vals[j, 0] < vals[i, 0] or vals[j, 1] < vals[i, 1]):
                eff[i] = False
                break
    return pd.Series(eff, index=df.index)


def replay_saved_draws(
    mult_npz_path: Path,
    ss_npz_path: Path,
    zw_npz_path: Path,
    series_masks: list[np.ndarray],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    mult_npz = np.load(mult_npz_path)
    ss_npz = np.load(ss_npz_path)
    zw_npz = np.load(zw_npz_path)
    S, N = ss_npz["S"], ss_npz["N"]
    S_zero, N_zero = zw_npz["S_zero"], zw_npz["N_zero"]

    obs_res = evaluate_endpoints_from_multiplicity(np.ones((1, len(N))), S, N, S_zero, N_zero)
    sb_res = evaluate_endpoints_from_multiplicity(np.ones((1, len(N))), S, N, S_zero, N_zero, series_cluster_masks=series_masks, series_balanced=True)

    prim_rows, sens_rows = [], []
    for scheme, key in [("STRATIFIED_SERIES_IMAGE_CLUSTER", "stratified_mult"), ("UNSTRATIFIED_IMAGE_CLUSTER", "unstratified_mult")]:
        W = mult_npz[key]
        for is_sb, estimand, obs_r in [(False, "OBSERVATION_POOLED", obs_res), (True, "SERIES_BALANCED", sb_res)]:
            is_prim = (scheme == "STRATIFIED_SERIES_IMAGE_CLUSTER") and (not is_sb)
            res = evaluate_endpoints_from_multiplicity(W, S, N, S_zero, N_zero, series_cluster_masks=series_masks if is_sb else None, series_balanced=is_sb)
            for eid in ENDPOINT_IDS:
                iv = compute_intervals(res["effects"][eid][0], res["valid"][eid], include_bonferroni=is_prim)
                row = {"scheme": scheme, "estimand": estimand, "endpoint_id": eid, "observed_delta_um": float(obs_r["effects"][eid][0][0]), **iv}
                if is_prim:
                    prim_rows.append(row)
                else:
                    sens_rows.append(row)
    return pd.DataFrame(prim_rows), pd.DataFrame(sens_rows)
