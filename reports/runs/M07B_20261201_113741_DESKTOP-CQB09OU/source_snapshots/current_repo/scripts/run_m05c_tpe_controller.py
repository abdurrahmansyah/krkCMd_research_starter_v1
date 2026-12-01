"""
scripts/run_m05c_tpe_controller.py

Persistent round-robin Optuna TPE controller for M05C (.venv-hpo).
Enforces:
  - D-012B remaining per-model trial allocations (max 84 additional trials)
  - D-012E TPESampler(seed=42, n_startup_trials=3), NopPruner(), no automatic retries
  - 43,200s cumulative global HPO worker budget (including Run 13 2,407.667s)
  - Scope A strict partition isolation (--train-npz / --train-meta only)
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import optuna

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
from evaluation.m05c_search_spaces import decode_optuna_params, get_optuna_distributions  # noqa: E402

BASELINE_PY = ROOT / ".venv" / "Scripts" / "python.exe"

optuna.logging.set_verbosity(optuna.logging.WARNING)

ENV_EXECS = {
    "ML01": ROOT / ".venv" / "Scripts" / "python.exe",
    "ML02": ROOT / ".venv" / "Scripts" / "python.exe",
    "ML04": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "ML05": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "ML06": ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "DL02": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "DL03": ROOT / ".venv-deep" / "Scripts" / "python.exe",
    "SG06": ROOT / ".venv-signal-hydra" / "Scripts" / "python.exe",
}

GLOBAL_CAP_SEC = 43200.0
WORKER_MAX_SEC = 3600


def _compute_pooled_oof_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, Optional[float]]:
    err = y_pred - y_true
    abs_err = np.abs(err)
    mae = float(np.mean(abs_err))
    mse = float(np.mean(err ** 2))
    rmse = float(np.sqrt(mse))
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else None

    vt = float(np.var(y_true, ddof=0))
    vp = float(np.var(y_pred, ddof=0))
    cov = float(np.mean((y_true - np.mean(y_true)) * (y_pred - np.mean(y_pred))))
    denom = vt + vp + (float(np.mean(y_true) - np.mean(y_pred)) ** 2)
    ccc = float((2.0 * cov) / denom) if denom > 0 else None
    return {
        "mae_um": mae,
        "rmse_um": rmse,
        "mse_um2": mse,
        "median_ae_um": float(np.median(abs_err)),
        "r2": r2,
        "bias_um": float(np.mean(err)),
        "p90_ae_um": float(np.percentile(abs_err, 90)),
        "p95_ae_um": float(np.percentile(abs_err, 95)),
        "max_ae_um": float(np.max(abs_err)),
        "lins_ccc": ccc,
    }


def _read_csv_dicts(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--m05-dir", required=True)
    args = parser.parse_args()

    run_dir = Path(args.run_dir)
    m05_dir = Path(args.m05_dir)
    run_id = run_dir.name

    budget_rec = json.loads((run_dir / "governance" / "M05C_HISTORICAL_BUDGET_RECONCILIATION.json").read_text(encoding="utf-8"))
    used_hpo_sec = float(budget_rec["m05_total_hpo_worker_sec"])

    cont_ledger = run_dir / "tables" / "M05C_CONTINUATION_BUDGET_LEDGER.jsonl"
    if cont_ledger.exists():
        for ln in cont_ledger.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                used_hpo_sec += float(json.loads(ln).get("elapsed_sec", 0.0))

    alloc_rows = _read_csv_dicts(run_dir / "governance" / "M05C_REMAINING_TRIAL_ALLOCATIONS.csv")
    remaining = {r["model_id"]: int(r["remaining_trials_m05c"]) for r in alloc_rows if int(r["remaining_trials_m05c"]) > 0}
    completed_so_far = {r["model_id"]: int(r["completed_in_m05"]) for r in alloc_rows}

    db_path = run_dir / "studies" / "m05c_optuna_studies.db"
    storage_url = f"sqlite:///{db_path}"
    studies = {
        mid: optuna.load_study(
            study_name=f"m05c_{mid}",
            storage=storage_url,
            sampler=optuna.samplers.TPESampler(seed=42, n_startup_trials=3),
            pruner=optuna.pruners.NopPruner(),
        )
        for mid in remaining
    }

    # Track known config hashes from imported baselines to detect exact duplicates
    known_hashes: Dict[str, Dict[str, Any]] = {}
    for mid, st in studies.items():
        known_hashes[mid] = {}
        for t in st.trials:
            if t.state == optuna.trial.TrialState.COMPLETE:
                dec = decode_optuna_params(mid, t.params)
                h = hashlib.sha256(json.dumps(dec, sort_keys=True).encode("utf-8")).hexdigest().upper()
                known_hashes[mid][h] = {"trial_id": t.user_attrs.get("canonical_trial_id", f"{mid}_t00"), "mae_um": t.value}

    train_npz = run_dir / "authorized_data" / "m05c_train_only.npz"
    train_meta = run_dir / "authorized_data" / "m05c_train_meta.csv"
    inner_manifest = m05_dir / "splits" / "M05_INNER_CV_MANIFEST.csv"

    trial_records = []
    model_order = ["ML01", "ML02", "ML04", "ML05", "ML06", "DL02", "DL03", "SG06"]

    # Round-robin across studies until all remaining == 0 or budget exhausted
    round_idx = 0
    while any(remaining.get(m, 0) > 0 for m in model_order):
        round_idx += 1
        any_launched = False
        for mid in model_order:
            if remaining.get(mid, 0) <= 0:
                continue
            rem_sec = GLOBAL_CAP_SEC - used_hpo_sec
            if rem_sec < 45.0:
                print(f"BUDGET_EXHAUSTED remaining={rem_sec:.2f}s", flush=True)
                remaining[mid] = 0
                continue

            any_launched = True
            t_num = completed_so_far[mid] + 1
            completed_so_far[mid] = t_num
            remaining[mid] -= 1

            trial_id = f"{mid}_t{t_num:02d}_optuna"
            trial_dir = run_dir / "trials" / trial_id
            if trial_dir.exists():
                raise FileExistsError(f"Canonical trial directory already exists: {trial_dir}")
            trial_dir.mkdir(parents=True, exist_ok=False)

            dists = get_optuna_distributions(mid)
            opt_trial = studies[mid].ask(dists)
            dec_cfg = decode_optuna_params(mid, opt_trial.params)
            cfg_bytes = json.dumps(dec_cfg, sort_keys=True, indent=2).encode("utf-8")
            cfg_hash = hashlib.sha256(cfg_bytes).hexdigest().upper()
            cfg_path = trial_dir / "config.json"
            cfg_path.write_bytes(cfg_bytes)

            with (run_dir / "tables" / "M05C_TRIAL_CONFIGURATIONS.jsonl").open("a", encoding="utf-8") as cf:
                cf.write(json.dumps({"model_id": mid, "trial_id": trial_id, "config_sha256": cfg_hash, "optuna_params": opt_trial.params, "decoded_config": dec_cfg}) + "\n")

            # Check exact effective-config duplicate
            if cfg_hash in known_hashes[mid]:
                prev = known_hashes[mid][cfg_hash]
                studies[mid].tell(opt_trial, float(prev["mae_um"]))
                rec = {
                    "model_id": mid,
                    "trial_id": trial_id,
                    "config_sha256": cfg_hash,
                    "status": "DUPLICATE_SKIPPED_REUSED",
                    "duplicate_of": prev["trial_id"],
                    "pooled_raw_mae_um": float(prev["mae_um"]),
                    "total_wall_sec": 0.0,
                }
                trial_records.append(rec)
                print(f"[R{round_idx}] {trial_id}: DUPLICATE of {prev['trial_id']} (mae={prev['mae_um']:.4f})", flush=True)
                continue

            # Run 3 inner folds sequentially
            fold_ok = True
            trial_wall = 0.0
            all_y_true = []
            all_y_raw = []
            all_y_clip = []
            all_rows_header = None
            all_rows_data = []

            for fold_id in [0, 1, 2]:
                rem_now = GLOBAL_CAP_SEC - used_hpo_sec
                if rem_now < 20.0:
                    fold_ok = False
                    break
                timeout = min(WORKER_MAX_SEC, int(rem_now))
                fold_dir = trial_dir / f"fold_{fold_id}"
                fold_dir.mkdir(parents=True, exist_ok=False)
                es_manifest = m05_dir / "splits" / "M05_EARLY_STOPPING_MANIFESTS" / f"fold_{fold_id}_early_stopping.csv"
                runner_out = fold_dir / "runner_result.json"
                wrap_cmd = [
                    str(BASELINE_PY),
                    str(ROOT / "scripts" / "run_monitored_fold.py"),
                    "--python-exec", str(ENV_EXECS[mid]),
                    "--timeout-sec", str(timeout),
                    *(["--monitor-gpu"] if mid in {"DL02", "DL03"} else []),
                    "--runner-out", str(runner_out),
                    "--",
                    "--run-id", run_id,
                    "--study-id", f"m05c_{mid}",
                    "--model-id", mid,
                    "--trial-id", trial_id,
                    "--fold-id", str(fold_id),
                    "--attempt-id", f"{trial_id}_f{fold_id}",
                    "--config-id", trial_id,
                    "--inner-cv-manifest", str(inner_manifest),
                    "--es-manifest", str(es_manifest),
                    "--config-json", str(cfg_path),
                    "--out-dir", str(fold_dir),
                    "--seed", "42",
                    "--train-npz", str(train_npz),
                    "--train-meta", str(train_meta),
                ]
                subprocess.run(wrap_cmd, cwd=ROOT, check=True)
                res = json.loads(runner_out.read_text(encoding="utf-8"))
                wall = float(res.get("elapsed_sec") or 0.0)
                trial_wall += wall
                used_hpo_sec += wall
                with cont_ledger.open("a", encoding="utf-8") as lf:
                    lf.write(json.dumps({
                        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                        "model_id": mid,
                        "trial_id": trial_id,
                        "fold_id": fold_id,
                        "elapsed_sec": wall,
                        "cumulative_hpo_sec": round(used_hpo_sec, 3),
                        "returncode": res.get("returncode"),
                    }) + "\n")

                wp = fold_dir / "worker_result.json"
                pp = fold_dir / "fold_predictions.csv"
                ok = (
                    res.get("returncode") == 0
                    and wp.exists()
                    and pp.exists()
                    and not res.get("timed_out")
                    and not res.get("suspend_detected")
                    and res.get("violation_reason") is None
                )
                if not ok:
                    fold_ok = False
                    break

                with pp.open("r", encoding="utf-8", newline="") as pf:
                    reader = csv.DictReader(pf)
                    if all_rows_header is None:
                        all_rows_header = reader.fieldnames
                    for r in reader:
                        all_rows_data.append(r)
                        all_y_true.append(float(r["y_true_um"]))
                        all_y_raw.append(float(r["y_pred_raw_um"]))
                        all_y_clip.append(float(r["y_pred_nonnegative_um"]))

            if fold_ok and len(all_y_true) == 12216:
                all_rows_data.sort(key=lambda r: int(r["source_row_id"]))
                oof_gz = trial_dir / "oof_predictions.csv.gz"
                with gzip.open(oof_gz, "wt", encoding="utf-8", newline="") as gf:
                    w = csv.DictWriter(gf, fieldnames=all_rows_header)
                    w.writeheader()
                    w.writerows(all_rows_data)

                yt = np.array(all_y_true, dtype=np.float64)
                ypr = np.array(all_y_raw, dtype=np.float64)
                ypc = np.array(all_y_clip, dtype=np.float64)
                m_raw = _compute_pooled_oof_metrics(yt, ypr)
                m_clip = _compute_pooled_oof_metrics(yt, ypc)

                opt_trial.set_user_attr("canonical_trial_id", trial_id)
                opt_trial.set_user_attr("config_sha256", cfg_hash)
                opt_trial.set_user_attr("rmse_um", m_raw["rmse_um"])
                opt_trial.set_user_attr("lins_ccc", m_raw["lins_ccc"])
                opt_trial.set_user_attr("clipped_mae_um", m_clip["mae_um"])
                studies[mid].tell(opt_trial, float(m_raw["mae_um"]))
                known_hashes[mid][cfg_hash] = {"trial_id": trial_id, "mae_um": m_raw["mae_um"]}

                rec = {
                    "model_id": mid,
                    "trial_id": trial_id,
                    "config_sha256": cfg_hash,
                    "status": "COMPLETE",
                    "duplicate_of": "",
                    "pooled_raw_mae_um": m_raw["mae_um"],
                    "pooled_raw_rmse_um": m_raw["rmse_um"],
                    "pooled_lins_ccc": m_raw["lins_ccc"],
                    "pooled_clipped_mae_um": m_clip["mae_um"],
                    "total_wall_sec": round(trial_wall, 3),
                    "cumulative_hpo_sec": round(used_hpo_sec, 3),
                }
                print(f"[R{round_idx}] {trial_id}: COMPLETE mae={m_raw['mae_um']:.4f} wall={trial_wall:.1f}s cum={used_hpo_sec:.1f}s", flush=True)
            else:
                studies[mid].tell(opt_trial, state=optuna.trial.TrialState.FAIL)
                rec = {
                    "model_id": mid,
                    "trial_id": trial_id,
                    "config_sha256": cfg_hash,
                    "status": "FAILED",
                    "duplicate_of": "",
                    "pooled_raw_mae_um": None,
                    "pooled_raw_rmse_um": None,
                    "pooled_lins_ccc": None,
                    "pooled_clipped_mae_um": None,
                    "total_wall_sec": round(trial_wall, 3),
                    "cumulative_hpo_sec": round(used_hpo_sec, 3),
                }
                print(f"[R{round_idx}] {trial_id}: FAILED wall={trial_wall:.1f}s cum={used_hpo_sec:.1f}s", flush=True)

            trial_records.append(rec)
            # Persist progress atomically after every trial
            if trial_records:
                hist_path = run_dir / "tables" / "m05c_new_tpe_trials.json"
                hist_path.write_text(json.dumps(trial_records, indent=2), encoding="utf-8")

        if not any_launched:
            break

    print(f"TPE_CONTROLLER_DONE new_trials={len(trial_records)} cumulative_hpo_sec={used_hpo_sec:.2f}")


if __name__ == "__main__":
    main()
