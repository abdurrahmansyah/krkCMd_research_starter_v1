
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[4] if 'reports' in str(Path(__file__).resolve()) else Path(r'c:\PROJECT\krkCMd_research_starter_v1')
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
