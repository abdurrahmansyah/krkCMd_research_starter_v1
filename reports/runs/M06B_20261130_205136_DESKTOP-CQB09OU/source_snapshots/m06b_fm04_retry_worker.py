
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
