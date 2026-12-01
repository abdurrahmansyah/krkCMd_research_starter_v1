"""
scripts/run_m05_non_optuna_stages.py

Executes the non-Optuna authorized M05 stages:
  - Stage B: scientific_v1 3-fold inner CV baselines for all 9 Balanced candidates
  - Stage C (FM03 discrete only): 2 additional TabICLv2 inference configs (total 3 trials)
  - Stage D: Fixed scientific anchors (RF01, RF02, RF05) on the exact same 3-fold inner CV
Enforces the persistent 43,200s global HPO budget ledger (D-011F).
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
from evaluation.metrics import compute_measurement_agreement, compute_predictive_accuracy  # noqa: E402
from resource_policy import refresh_available_resources, run_monitored_subprocess  # noqa: E402

ENV_EXECS = {
    ".venv": ROOT / ".venv" / "Scripts" / "python.exe",
    ".venv-boost": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    ".venv-deep": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    ".venv-signal-hydra": ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
    ".venv-foundation": ROOT / ".venv-foundation" / "Scripts" / "python.exe",
}

GLOBAL_HPO_BUDGET_SEC = 43200.0
WORKER_MAX_TIMEOUT_SEC = 3600


def run_trial_3folds(
    run_dir: Path,
    model_id: str,
    study_id: str,
    trial_id: str,
    config_id: str,
    cfg_dict: Dict[str, Any],
    env_key: str,
    is_hpo_ledger: bool,
    ledger_path: Path,
    used_hpo_sec: float,
) -> Dict[str, Any]:
    run_id = run_dir.name
    base_dir = run_dir / ("trials" if is_hpo_ledger else "fixed_anchors")
    actual_trial_id = trial_id
    trial_dir = base_dir / actual_trial_id
    r_idx = 2
    while trial_dir.exists():
        actual_trial_id = f"{trial_id}_r{r_idx}"
        trial_dir = base_dir / actual_trial_id
        r_idx += 1
    trial_dir.mkdir(parents=True, exist_ok=True)
    trial_id = actual_trial_id
    cfg_path = trial_dir / "config.json"
    cfg_path.write_text(json.dumps(cfg_dict, indent=2), encoding="utf-8")

    fold_dfs = []
    fold_metrics = []
    trial_ok = True
    trial_elapsed = 0.0

    for fold_id in [0, 1, 2]:
        rem = GLOBAL_HPO_BUDGET_SEC - used_hpo_sec
        if is_hpo_ledger and rem < 30.0:
            trial_ok = False
            break
        timeout = min(WORKER_MAX_TIMEOUT_SEC, int(rem)) if is_hpo_ledger else WORKER_MAX_TIMEOUT_SEC
        attempt_id = f"{trial_id}_f{fold_id}"
        fold_dir = trial_dir / f"fold_{fold_id}"
        if fold_dir.exists() and (fold_dir / "worker_result.json").exists():
            raise FileExistsError(f"Immutable attempt directory already exists: {fold_dir}")
        fold_dir.mkdir(parents=True, exist_ok=True)

        es_manifest = run_dir / "splits" / "M05_EARLY_STOPPING_MANIFESTS" / f"fold_{fold_id}_early_stopping.csv"
        inner_manifest = run_dir / "splits" / "M05_INNER_CV_MANIFEST.csv"
        budget = refresh_available_resources(ROOT)

        cmd = [
            str(ENV_EXECS[env_key]),
            "-m", "src.evaluation.m05_inner_cv_worker",
            "--run-id", run_id,
            "--study-id", study_id,
            "--model-id", model_id,
            "--trial-id", trial_id,
            "--fold-id", str(fold_id),
            "--attempt-id", attempt_id,
            "--config-id", config_id,
            "--inner-cv-manifest", str(inner_manifest),
            "--es-manifest", str(es_manifest),
            "--config-json", str(cfg_path),
            "--out-dir", str(fold_dir),
            "--seed", "42",
        ]
        res = run_monitored_subprocess(
            cmd,
            timeout_sec=timeout,
            cpu_threads=16,
            ram_budget_bytes=budget.ram_budget_bytes,
            vram_budget_bytes=budget.vram_budget_bytes,
            monitor_gpu=(env_key in {".venv-deep", ".venv-foundation"}),
            cwd=ROOT,
        )
        (fold_dir / "runner_result.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
        wall = float(res.get("elapsed_sec") or 0.0)
        trial_elapsed += wall

        if is_hpo_ledger:
            used_hpo_sec += wall
            with ledger_path.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps({
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "model_id": model_id,
                    "trial_id": trial_id,
                    "fold_id": fold_id,
                    "elapsed_sec": wall,
                    "cumulative_hpo_sec": round(used_hpo_sec, 3),
                    "returncode": res.get("returncode"),
                }) + "\n")

        wp = fold_dir / "worker_result.json"
        ok = (
            res.get("returncode") == 0
            and wp.exists()
            and not res.get("timed_out")
            and not res.get("suspend_detected")
            and res.get("violation_reason") is None
        )
        if not ok:
            trial_ok = False
            break
        w = json.loads(wp.read_text(encoding="utf-8"))
        fold_metrics.append(w)
        fold_dfs.append(pd.read_csv(fold_dir / "fold_predictions.csv"))

    pooled_raw = {}
    pooled_clip = {}
    if trial_ok and len(fold_dfs) == 3:
        oof = pd.concat(fold_dfs, ignore_index=True).sort_values("source_row_id").reset_index(drop=True)
        assert len(oof) == 12216 and oof["source_row_id"].nunique() == 12216
        oof.to_csv(trial_dir / "oof_predictions.csv.gz", index=False, compression="gzip")

        yt = oof["y_true_um"].to_numpy(dtype=np.float64)
        yp_r = oof["y_pred_raw_um"].to_numpy(dtype=np.float64)
        yp_c = oof["y_pred_nonnegative_um"].to_numpy(dtype=np.float64)
        pooled_raw = {**compute_predictive_accuracy(yt, yp_r), **compute_measurement_agreement(yt, yp_r)}
        pooled_clip = {**compute_predictive_accuracy(yt, yp_c), **compute_measurement_agreement(yt, yp_c)}

    return {
        "model_id": model_id,
        "study_id": study_id,
        "trial_id": trial_id,
        "config_id": config_id,
        "is_hpo_ledger": is_hpo_ledger,
        "status": "COMPLETE" if trial_ok else "FAILED",
        "total_wall_sec": round(trial_elapsed, 3),
        "used_hpo_sec_after": round(used_hpo_sec, 3),
        "pooled_raw": pooled_raw,
        "pooled_clip": pooled_clip,
        "fold_metrics": fold_metrics,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    args = parser.parse_args()

    run_dir = Path(args.run_dir)
    m04a_cfg = yaml.safe_load((ROOT / "reports" / "runs" / "M04A_20261126_145808_DESKTOP-CQB09OU" / "M04A_SCIENTIFIC_CONFIGURATIONS.yaml").read_text(encoding="utf-8"))
    frozen_ss = yaml.safe_load((run_dir / "configurations" / "M05_FROZEN_SEARCH_SPACES.yaml").read_text(encoding="utf-8"))

    ledger_path = run_dir / "tables" / "M05_BUDGET_LEDGER.jsonl"
    used_hpo_sec = 0.0
    if ledger_path.exists():
        for ln in ledger_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                used_hpo_sec += float(json.loads(ln).get("elapsed_sec", 0.0))
    all_summaries = []

    # Stage B: 9 scientific_v1 inner-CV baselines
    hpo_models = ["ML01", "ML02", "ML04", "ML05", "ML06", "DL02", "DL03", "FM03", "SG06"]
    for mid in hpo_models:
        mcfg = m04a_cfg["models"][mid]
        print(f"=== STAGE B BASELINE {mid} ===", flush=True)
        s = run_trial_3folds(
            run_dir, mid, f"study_{mid}", f"{mid}_t00_scientific_v1", "scientific_v1",
            mcfg["scientific_v1"], mcfg["environment"], True, ledger_path, used_hpo_sec,
        )
        used_hpo_sec = s["used_hpo_sec_after"]
        all_summaries.append(s)
        print(f"=== DONE {mid}: {s['status']} oof_mae={s['pooled_raw'].get('mae_um')} used_hpo={used_hpo_sec:.1f}s ===", flush=True)

    # Stage C (FM03 discrete only): 2 additional inference configs
    for t_cfg in frozen_ss["search_spaces"]["FM03"]["discrete_inference_trials"][1:]:
        tid = t_cfg["trial_id"]
        cfg_clean = {k: v for k, v in t_cfg.items() if k != "trial_id"}
        print(f"=== STAGE C FM03 DISCRETE {tid} ===", flush=True)
        s = run_trial_3folds(
            run_dir, "FM03", "study_FM03", tid, tid,
            cfg_clean, ".venv-foundation", True, ledger_path, used_hpo_sec,
        )
        used_hpo_sec = s["used_hpo_sec_after"]
        all_summaries.append(s)
        print(f"=== DONE {tid}: {s['status']} oof_mae={s['pooled_raw'].get('mae_um')} used_hpo={used_hpo_sec:.1f}s ===", flush=True)

    # Stage D: Fixed scientific anchors (RF01, RF02, RF05) — separate from HPO budget ledger
    for mid in ["RF01", "RF02", "RF05"]:
        mcfg = m04a_cfg["models"][mid]
        print(f"=== STAGE D FIXED ANCHOR {mid} ===", flush=True)
        s = run_trial_3folds(
            run_dir, mid, "fixed_anchors", f"{mid}_fixed_scientific_v1", "scientific_v1",
            mcfg["scientific_v1"], mcfg["environment"], False, ledger_path, used_hpo_sec,
        )
        all_summaries.append(s)
        print(f"=== DONE ANCHOR {mid}: {s['status']} oof_mae={s['pooled_raw'].get('mae_um')} ===", flush=True)

    (run_dir / "tables" / "m05_non_optuna_summaries.json").write_text(json.dumps(all_summaries, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
