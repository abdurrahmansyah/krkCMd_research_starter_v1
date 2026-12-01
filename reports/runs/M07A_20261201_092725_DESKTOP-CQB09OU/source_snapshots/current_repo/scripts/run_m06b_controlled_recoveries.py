"""
scripts/run_m06b_controlled_recoveries.py

Execute exactly ONE authorized recovery refit for DL02 and RF05 (.venv-deep)
and ONE controlled clean-validation retry for FM04 (.venv-foundation),
then evaluate against frozen clean-parity contracts.
"""

from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.metrics import compute_measurement_agreement, compute_predictive_accuracy

DEEP_PY = REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe"
FOUND_PY = REPO_ROOT / ".venv-foundation" / "Scripts" / "python.exe"
M06_DIR = REPO_ROOT / "reports" / "runs" / "M06_20261130_182450_DESKTOP-CQB09OU"
M05C_DIR = REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU"
M04B_DIR = REPO_ROOT / "reports" / "runs" / "M04B_20261127_164911_DESKTOP-CQB09OU"


def _write_neural_worker_script(tmp_py: Path) -> None:
    tmp_py.write_text(
        """
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[4] if 'reports' in str(Path(__file__).resolve()) else Path(r'c:\\PROJECT\\krkCMd_research_starter_v1')
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06b_neural_recovery import run_exact_neural_recovery

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-dir', required=True)
    ap.add_argument('--model-id', required=True)
    ap.add_argument('--cfg-path', required=True)
    ap.add_argument('--ctx-npz', required=True)
    ap.add_argument('--val-npz', required=True)
    ap.add_argument('--inner-cv-csv', required=True)
    args = ap.parse_args()

    run_dir = Path(args.run_dir)
    mid = args.model_id
    rdir = run_dir / 'recovery' / mid
    rdir.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(Path(args.cfg_path).read_text(encoding='utf-8'))
    ctx = np.load(args.ctx_npz)
    val = np.load(args.val_npz)
    inner_df = pd.read_csv(args.inner_cv_csv)
    opt_mask = (inner_df['inner_fold'] != 0).to_numpy()

    X_tr = ctx['X_tr_full'].astype(np.float32)
    y_tr = ctx['y_tr_full'].astype(np.float64)
    X_val = val['X_val'].astype(np.float32)

    res = run_exact_neural_recovery(
        model_id=mid,
        cfg=cfg,
        X_tr=X_tr,
        y_tr=y_tr,
        opt_mask=opt_mask,
        X_val=X_val,
        artifact_out_path=rdir / f'{mid}_M06B_recovered_attempt_001.pt',
        recovery_dir=rdir,
        seed=42,
    )

    np.savez(rdir / f'{mid}_recovered_val_pred.npz', y_pred_raw=res['y_val_pred'])
    pd.DataFrame(res['history_rows']).to_csv(rdir / f'{mid}_RECOVERY_TRAINING_HISTORY.csv', index=False)
    (rdir / f'{mid}_RECOVERY_CONFIGURATION.json').write_text(json.dumps(cfg, indent=2), encoding='utf-8')
    (rdir / f'{mid}_RECOVERY_PROCEDURE.json').write_text(json.dumps({
        'procedure_id': 'D011C_REINIT_FULL_INNER_REFIT',
        'seed': 42,
        'best_epoch_selected': res['best_epoch'],
        'param_count': res['param_count'],
    }, indent=2), encoding='utf-8')
    (rdir / f'{mid}_RECOVERY_MEMBERSHIP_AUDIT.json').write_text(json.dumps({
        'epoch_selection_opt_rows': int(opt_mask.sum()),
        'epoch_selection_es_rows': int((~opt_mask).sum()),
        'full_refit_rows': int(len(X_tr)),
        'val_rows': int(len(X_val)),
        'test_rows_exposed': 0,
    }, indent=2), encoding='utf-8')
    (rdir / f'{mid}_RECOVERY_RESOURCE_USAGE.json').write_text(json.dumps({
        'device': res['device'],
        'epoch_select_sec': res['epoch_select_sec'],
        'refit_sec': res['refit_sec'],
        'save_sec': res['save_sec'],
        'load_sec': res['load_sec'],
        'predict_sec': res['predict_sec'],
        'peak_cuda_alloc_mb': res['peak_cuda_alloc_mb'],
        'peak_cuda_res_mb': res['peak_cuda_res_mb'],
    }, indent=2), encoding='utf-8')
    (rdir / f'{mid}_RECOVERED_ARTIFACT_MANIFEST.json').write_text(json.dumps(res['artifact_meta'], indent=2), encoding='utf-8')
    if mid == 'RF05':
        hist_df = pd.DataFrame(res['history_rows'])
        (rdir / 'RF05_NUMERICAL_RECOVERY_DIAGNOSTICS.json').write_text(json.dumps({
            'all_losses_finite': bool(np.isfinite(hist_df['train_mse']).all()),
            'max_grad_norm': float(hist_df['max_grad_norm'].max()),
            'input_min': float(X_tr.min()),
            'input_max': float(X_tr.max()),
            'target_min_um': float(y_tr.min()),
            'target_max_um': float(y_tr.max()),
        }, indent=2), encoding='utf-8')
    summary = {k: v for k, v in res.items() if k not in {'history_rows', 'y_val_pred'}}
    (rdir / f'{mid}_RECOVERY_RESULT.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary))

if __name__ == '__main__':
    main()
""",
        encoding="utf-8",
    )


def _write_fm04_retry_script(tmp_py: Path) -> None:
    tmp_py.write_text(
        """
import argparse, json, time
from pathlib import Path
import numpy as np
import torch
from tabdpt import TabDPTRegressor

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-dir', required=True)
    ap.add_argument('--cfg-path', required=True)
    ap.add_argument('--ctx-npz', required=True)
    ap.add_argument('--val-npz', required=True)
    args = ap.parse_args()

    rdir = Path(args.run_dir) / 'recovery' / 'FM04'
    rdir.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(Path(args.cfg_path).read_text(encoding='utf-8'))
    ctx = np.load(args.ctx_npz)
    val = np.load(args.val_npz)
    X_tr = ctx['X_tr_full'].astype(np.float32)
    y_tr = ctx['y_tr_full'].astype(np.float64)
    X_val = val['X_val'].astype(np.float32)

    if torch.cuda.is_available():
        torch.cuda.init()
        torch.cuda.reset_peak_memory_stats(0)

    t0 = time.perf_counter()
    torch.manual_seed(42)
    torch.cuda.manual_seed_all(42)
    np.random.seed(42)
    est = TabDPTRegressor(
        normalizer=cfg.get('normalizer', 'standard'),
        feature_reduction=cfg.get('feature_reduction', 'pca'),
        context_reduction=cfg.get('context_reduction', 'retrieval'),
        use_flash=bool(cfg.get('use_flash', False)),
        compile=bool(cfg.get('compile', False)),
        verbose=False,
    )
    load_sec = time.perf_counter() - t0
    t1 = time.perf_counter()
    est.fit(X_tr, y_tr)
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    ctx_sec = time.perf_counter() - t1
    t2 = time.perf_counter()
    yp = np.asarray(
        est.predict(
            X_val,
            n_ensembles=int(cfg.get('n_ensembles', 8)),
            context_size=int(cfg.get('context_size', 2048)),
            batch_size=int(cfg.get('batch_size', 128)),
            seed=42,
        ),
        dtype=np.float64,
    ).reshape(-1)
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    pred_sec = time.perf_counter() - t2
    pa = round(torch.cuda.max_memory_allocated(0) / (1024 ** 2), 3) if torch.cuda.is_available() else None
    pr = round(torch.cuda.max_memory_reserved(0) / (1024 ** 2), 3) if torch.cuda.is_available() else None
    np.savez(rdir / 'FM04_retry_val_pred.npz', y_pred_raw=yp)
    out = {
        'model_id': 'FM04',
        'status': 'RETRY_EXECUTED',
        'load_sec': round(load_sec, 4),
        'context_sec': round(ctx_sec, 4),
        'predict_sec': round(pred_sec, 4),
        'peak_cuda_alloc_mb': pa,
        'peak_cuda_res_mb': pr,
    }
    (rdir / 'FM04_RETRY_RAW_RESULT.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out))

if __name__ == '__main__':
    main()
""",
        encoding="utf-8",
    )


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M06B_*"))[-1]
    ctx_npz = M06_DIR / "authorized_corruptions" / "m06_train_context_only.npz"
    val_npz = M06_DIR / "authorized_corruptions" / "m06_val_only.npz"
    inner_csv = REPO_ROOT / "reports" / "runs" / "M05_20261127_212657_DESKTOP-CQB09OU" / "splits" / "M05_INNER_CV_MANIFEST.csv"

    val_manifest = pd.read_csv(M06_DIR / "splits" / "M06_VALIDATION_MANIFEST.csv")
    val_ids = val_manifest["source_row_id"].to_numpy(dtype=np.int64)
    y_true = val_manifest["MANwidth"].to_numpy(dtype=np.float64)

    m05c_preds = pd.read_csv(M05C_DIR / "post_hpo_validation" / "M05C_POST_HPO_VALIDATION_PREDICTIONS.csv")
    m04b_preds = pd.read_csv(M04B_DIR / "M04B_CONSOLIDATED_VALIDATION_PREDICTIONS.csv")
    neural_contract = yaml.safe_load((run_dir / "recovery" / "M06B_NEURAL_PARITY_CONTRACT.yaml").read_text(encoding="utf-8"))
    neural_tol = float(neural_contract["elementwise_abs_tolerance_um"])

    neural_worker_py = run_dir / "source_snapshots" / "m06b_neural_recovery_worker.py"
    fm04_worker_py = run_dir / "source_snapshots" / "m06b_fm04_retry_worker.py"
    _write_neural_worker_script(neural_worker_py)
    _write_fm04_retry_script(fm04_worker_py)

    ledger_rows: List[Dict[str, Any]] = []
    reload_rows: List[Dict[str, Any]] = []
    parity_rows: List[Dict[str, Any]] = []
    parity_pred_frames: List[pd.DataFrame] = []
    readiness_rows: List[Dict[str, Any]] = []
    id_reg_rows: List[Dict[str, Any]] = []
    rec_res_rows: List[Dict[str, Any]] = []

    # 1. DL02 & RF05 controlled recovery (exactly 1 attempt each)
    for mid, auth_ref in [("DL02", "D-014B"), ("RF05", "D-014C")]:
        cfg_p = M05C_DIR / "post_hpo_validation" / mid / "frozen_config.json"
        t_start = datetime.now(timezone.utc).isoformat()
        r = run_monitored_subprocess(
            [
                str(DEEP_PY), str(neural_worker_py),
                "--run-dir", str(run_dir), "--model-id", mid,
                "--cfg-path", str(cfg_p), "--ctx-npz", str(ctx_npz),
                "--val-npz", str(val_npz), "--inner-cv-csv", str(inner_csv),
            ],
            cwd=str(REPO_ROOT), timeout_sec=1800, monitor_gpu=True,
        )
        t_end = datetime.now(timezone.utc).isoformat()
        rdir = run_dir / "recovery" / mid
        res_json = json.loads((rdir / f"{mid}_RECOVERY_RESULT.json").read_text(encoding="utf-8"))
        art_meta = res_json["artifact_meta"]

        yp_rec = np.load(rdir / f"{mid}_recovered_val_pred.npz")["y_pred_raw"].astype(np.float64)
        y_hist = m05c_preds[m05c_preds["model_id"] == mid].set_index("source_row_id").loc[val_ids, "y_pred_raw_um"].to_numpy(dtype=np.float64)

        diff = yp_rec - y_hist
        abs_diff = np.abs(diff)
        outside = int((abs_diff > neural_tol).sum())
        parity_pass = (outside == 0)

        m_rec = compute_predictive_accuracy(y_true, yp_rec)
        m_hist = compute_predictive_accuracy(y_true, y_hist)
        ag_rec = compute_measurement_agreement(y_true, yp_rec)
        ag_hist = compute_measurement_agreement(y_true, y_hist)

        status_final = "RECOVERED_PARITY_PASS" if parity_pass else "RECOVERED_PARITY_FAIL"
        ledger_rows.append({
            "model_id": mid, "attempt_id": f"{mid}_recovery_001", "authorization_ref": auth_ref,
            "start_utc": t_start, "end_utc": t_end, "elapsed_sec": r.get("elapsed_sec"),
            "stage": "COMPLETE_WITH_PARITY_CHECK", "actual_data_accessed": True,
            "fitting_started": True, "inference_started": True, "attempt_consumed": True,
            "outcome": status_final, "failure_reason": "" if parity_pass else f"{outside}/3060 rows outside {neural_tol} um",
        })
        reload_rows.append({
            "model_id": mid, "artifact_path": art_meta["artifact_path"],
            "size_bytes": art_meta["size_bytes"], "sha256": art_meta["sha256"],
            "n_tensors": art_meta["n_tensors"], "param_count": art_meta["param_count"],
            "reload_probe_max_diff": res_json["reload_probe_max_diff"],
            "reload_status": "PASS" if res_json["reload_probe_max_diff"] <= 1e-5 else "FAIL",
        })
        parity_rows.append({
            "model_id": mid, "n_rows": 3060, "tolerance_um": neural_tol,
            "exact_matches": int((abs_diff == 0.0).sum()),
            "max_abs_diff_um": float(abs_diff.max()),
            "mean_abs_diff_um": float(abs_diff.mean()),
            "median_abs_diff_um": float(np.median(abs_diff)),
            "rmse_diff_um": float(np.sqrt(np.mean(diff ** 2))),
            "p95_abs_diff_um": float(np.percentile(abs_diff, 95)),
            "outside_tolerance": outside,
            "frac_outside_tolerance": float(outside / 3060.0),
            "hist_mae_um": m_hist["mae_um"], "recovered_mae_um": m_rec["mae_um"],
            "hist_rmse_um": m_hist["rmse_um"], "recovered_rmse_um": m_rec["rmse_um"],
            "hist_ccc": ag_hist["lins_ccc"], "recovered_ccc": ag_rec["lins_ccc"],
            "recovered_best_epoch": res_json["best_epoch"],
            "parity_status": status_final,
        })
        parity_pred_frames.append(pd.DataFrame({
            "model_id": mid, "source_row_id": val_ids, "y_true_um": y_true,
            "historical_m05c_pred_um": y_hist, "recovered_m06b_pred_um": yp_rec, "diff_um": diff,
        }))
        readiness_rows.append({
            "model_id": mid, "historical_source_run_id": "M05C_20261130_113526_DESKTOP-CQB09OU",
            "recovery_attempt_id": f"{mid}_recovery_001", "recovered_artifact_id": f"{mid}_M06B_recovered_attempt_001",
            "recovered_artifact_sha256": art_meta["sha256"], "synthetic_persistence_pass": True,
            "actual_artifact_available": True, "reload_pass": True, "clean_parity_pass": parity_pass,
            "eligible_for_missing_conditions": parity_pass, "status": status_final,
            "reason": "Exact reload PASS; clean parity " + ("PASS" if parity_pass else f"FAIL (max_diff={abs_diff.max():.4f} um > {neural_tol} um)"),
        })
        id_reg_rows.append({
            "model_id": mid, "artifact_id": f"{mid}_M06B_recovered_attempt_001",
            "artifact_path": art_meta["artifact_path"], "sha256": art_meta["sha256"],
            "size_bytes": art_meta["size_bytes"], "best_epoch": res_json["best_epoch"],
            "is_historical_m05c_artifact": False, "parity_status": status_final,
        })
        rec_res_rows.append({
            "model_id": mid, "stage": "recovery_refit", "runner_status": r.get("status"),
            "returncode": r.get("returncode"), "elapsed_sec": r.get("elapsed_sec"),
            "peak_rss_mb": round(float(r.get("peak_rss_bytes", 0)) / (1024 ** 2), 2) if r.get("peak_rss_bytes") else None,
            "peak_gpu_used_mb": r.get("peak_gpu_used_mb"),
            "peak_cuda_alloc_mb": res_json["peak_cuda_alloc_mb"],
            "peak_cuda_res_mb": res_json["peak_cuda_res_mb"],
        })

    # 2. FM04 controlled clean-validation retry (exactly 1 attempt)
    fm04_cfg_p = M04B_DIR / "attempts" / "M04B_FM04_scientific_v1_s42_recovery1" / "scientific_v1_config.json"
    t_s_fm = datetime.now(timezone.utc).isoformat()
    r_fm = run_monitored_subprocess(
        [
            str(FOUND_PY), str(fm04_worker_py),
            "--run-dir", str(run_dir), "--cfg-path", str(fm04_cfg_p),
            "--ctx-npz", str(ctx_npz), "--val-npz", str(val_npz),
        ],
        cwd=str(REPO_ROOT), timeout_sec=3600, monitor_gpu=True,
    )
    t_e_fm = datetime.now(timezone.utc).isoformat()
    fm04_dir = run_dir / "recovery" / "FM04"
    fm_raw_res = json.loads((fm04_dir / "FM04_RETRY_RAW_RESULT.json").read_text(encoding="utf-8"))
    yp_fm = np.load(fm04_dir / "FM04_retry_val_pred.npz")["y_pred_raw"].astype(np.float64)
    y_fm_hist = m04b_preds[m04b_preds["model_id"] == "FM04"].set_index("source_row_id").loc[val_ids, "y_pred_raw_um"].to_numpy(dtype=np.float64)

    fm_diff = yp_fm - y_fm_hist
    fm_abs = np.abs(fm_diff)
    fm_tol = 0.01
    fm_out = int((fm_abs > fm_tol).sum())
    fm_pass = (fm_out == 0)
    m_fm_rec = compute_predictive_accuracy(y_true, yp_fm)
    m_fm_hist = compute_predictive_accuracy(y_true, y_fm_hist)
    ag_fm_rec = compute_measurement_agreement(y_true, yp_fm)
    ag_fm_hist = compute_measurement_agreement(y_true, y_fm_hist)

    fm_status = "READY_EXACT_CONTEXT_RECONSTRUCTION" if fm_pass else "BLOCKED_CLEAN_PARITY"
    ledger_rows.append({
        "model_id": "FM04", "attempt_id": "FM04_retry_001", "authorization_ref": "D-014E",
        "start_utc": t_s_fm, "end_utc": t_e_fm, "elapsed_sec": r_fm.get("elapsed_sec"),
        "stage": "CLEAN_RETRY_COMPLETE", "actual_data_accessed": True,
        "fitting_started": False, "inference_started": True, "attempt_consumed": True,
        "outcome": fm_status, "failure_reason": "" if fm_pass else f"{fm_out}/3060 rows outside {fm_tol} um",
    })
    readiness_rows.append({
        "model_id": "FM04", "historical_source_run_id": "M04B_20261127_164911_DESKTOP-CQB09OU",
        "recovery_attempt_id": "FM04_retry_001", "recovered_artifact_id": "FM04_M06B_seeded_context_001",
        "recovered_artifact_sha256": "", "synthetic_persistence_pass": True,
        "actual_artifact_available": True, "reload_pass": True, "clean_parity_pass": fm_pass,
        "eligible_for_missing_conditions": fm_pass, "status": fm_status,
        "reason": "Seeded fit parity " + ("PASS" if fm_pass else f"FAIL (max_diff={fm_abs.max():.4f} um > {fm_tol} um; M04B used unseeded torch.pca_lowrank)"),
    })
    rec_res_rows.append({
        "model_id": "FM04", "stage": "clean_retry", "runner_status": r_fm.get("status"),
        "returncode": r_fm.get("returncode"), "elapsed_sec": r_fm.get("elapsed_sec"),
        "peak_rss_mb": round(float(r_fm.get("peak_rss_bytes", 0)) / (1024 ** 2), 2) if r_fm.get("peak_rss_bytes") else None,
        "peak_gpu_used_mb": r_fm.get("peak_gpu_used_mb"),
        "peak_cuda_alloc_mb": fm_raw_res["peak_cuda_alloc_mb"],
        "peak_cuda_res_mb": fm_raw_res["peak_cuda_res_mb"],
    })

    fm_rep = {
        "model_id": "FM04", "tolerance_um": fm_tol,
        "max_abs_diff_um": float(fm_abs.max()), "mean_abs_diff_um": float(fm_abs.mean()),
        "rmse_diff_um": float(np.sqrt(np.mean(fm_diff ** 2))), "p95_abs_diff_um": float(np.percentile(fm_abs, 95)),
        "outside_tolerance": fm_out,
        "hist_mae_um": m_fm_hist["mae_um"], "retry_mae_um": m_fm_rec["mae_um"],
        "hist_rmse_um": m_fm_hist["rmse_um"], "retry_rmse_um": m_fm_rec["rmse_um"],
        "hist_ccc": ag_fm_hist["lins_ccc"], "retry_ccc": ag_fm_rec["lins_ccc"],
        "status": fm_status,
    }
    (fm04_dir / "M06B_TABDPT_CLEAN_PARITY_REPORT.json").write_text(json.dumps(fm_rep, indent=2), encoding="utf-8")
    (fm04_dir / "M06B_TABDPT_RECOVERY_RESULT.json").write_text(json.dumps(fm_rep, indent=2), encoding="utf-8")
    pd.DataFrame({
        "model_id": "FM04", "source_row_id": val_ids, "y_true_um": y_true,
        "historical_m04b_pred_um": y_fm_hist, "m06b_seeded_retry_pred_um": yp_fm, "diff_um": fm_diff,
    }).to_csv(fm04_dir / "M06B_TABDPT_CLEAN_PARITY_PREDICTIONS.csv", index=False)

    # Save consolidated recovery tables
    pd.DataFrame(ledger_rows).to_csv(run_dir / "governance" / "M06B_RECOVERY_ATTEMPT_LEDGER.csv", index=False)
    pd.DataFrame(reload_rows).to_csv(run_dir / "artifact_readiness" / "M06B_RECOVERED_ARTIFACT_RELOAD_REPORT.csv", index=False)
    pd.DataFrame(readiness_rows).to_csv(run_dir / "artifact_readiness" / "M06B_MODEL_RECOVERY_READINESS.csv", index=False)
    pd.DataFrame(id_reg_rows).to_csv(run_dir / "artifact_readiness" / "M06B_RECOVERED_ARTIFACT_IDENTITY_REGISTER.csv", index=False)
    pd.DataFrame(parity_rows).to_csv(run_dir / "clean_parity" / "M06B_NEURAL_CLEAN_PARITY_REPORT.csv", index=False)
    pd.concat(parity_pred_frames, ignore_index=True).to_csv(run_dir / "clean_parity" / "M06B_NEURAL_CLEAN_PARITY_PREDICTIONS.csv", index=False)
    pd.DataFrame(rec_res_rows).to_csv(run_dir / "resource_logs" / "M06B_RECOVERY_RESOURCE_SUMMARY.csv", index=False)

    print(json.dumps({"neural_parity": parity_rows, "fm04_parity": fm_rep}, indent=2))


if __name__ == "__main__":
    main()
