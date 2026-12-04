
import gc, json, pickle, sys, time
from pathlib import Path
import numpy as np
REPO_ROOT = Path(__file__).resolve().parents[4]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
from src.features.m07a_representations import apply_representation

spec = json.loads(Path(sys.argv[1]).read_text())
jid = spec['job_id']
mid = spec['model_id']
out_dir = Path(spec['out_dir'])
d = np.load(spec['data_npz'])
X_raw = np.ascontiguousarray(d['X_tr_clean'], dtype=np.float32)
y_tr = np.ascontiguousarray(d['y_tr_clean'], dtype=np.float64)
pr = np.load(spec['probe_npz'])
Xp_raw = np.ascontiguousarray(pr['X_probe'], dtype=np.float32)
art_p = out_dir / f'{jid}_art.bin'
t0 = time.monotonic()

if mid == 'HY03_SINGLE_RAW':
    import torch
    from src.evaluation.m07c_hy03_persistence import predict_profiles_um
    from src.evaluation.m07c_hy03_persistence_v1_1 import save_hy03_v11_artifact
    from src.evaluation.m07c_hy03_training_v1_1 import train_hy03_v11_fixed_epochs
    from src.evaluation.m08b2_hy03_adapter import load_and_verify_hy03
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    dev = torch.device('cuda:0')
    m, std, _h, meta = train_hy03_v11_fixed_epochs(X_raw, y_tr, 'HY03-V01', epochs=int(spec['epochs']), batch_size=128, lr=0.001, weight_decay=0.0001, seed=42, device=dev)
    po, _ = predict_profiles_um(m, Xp_raw, 'HY03-V01', std, device=dev)
    save_hy03_v11_artifact(art_p, m, std, {'variant_id': 'HY03-V01', 'epochs': int(spec['epochs']), **meta})
    del m; gc.collect(); torch.cuda.empty_cache()
    mr, stdr, _mr, vinfo = load_and_verify_hy03(art_p, variant_id='HY03-V01', device=dev, expected_mu_train=float(np.mean(y_tr)), expected_std_train=float(max(np.std(y_tr, ddof=0), 1e-8)))
    pr_arr, _ = predict_profiles_um(mr, Xp_raw, 'HY03-V01', stdr, device=dev)
    max_diff = float(np.max(np.abs(np.asarray(po, dtype=np.float64) - np.asarray(pr_arr, dtype=np.float64))))
    res = {'max_abs_diff_um': max_diff, 'trainable_params': vinfo['trainable_params'], 'standardizer_verified': vinfo['standardizer_verified'], 'elapsed_sec': time.monotonic() - t0}
elif mid == 'ML01':
    from sklearn.ensemble import ExtraTreesRegressor
    Xf = apply_representation(X_raw, 'RP05'); Xpf = apply_representation(Xp_raw, 'RP05')
    est = ExtraTreesRegressor(n_estimators=300, max_depth=35, max_features=1.0, min_samples_leaf=3, n_jobs=16, random_state=42)
    est.fit(Xf, y_tr); po = est.predict(Xpf)
    with art_p.open('wb') as f: pickle.dump(est, f)
    with art_p.open('rb') as f: er = pickle.load(f)
    pr_arr = er.predict(Xpf)
    res = {'max_abs_diff_um': float(np.max(np.abs(po - pr_arr))), 'elapsed_sec': time.monotonic() - t0}
elif mid == 'DL03':
    from pytabkit import RealMLP_TD_Regressor
    Xf = apply_representation(X_raw, 'RP05'); Xpf = apply_representation(Xp_raw, 'RP05')
    est = RealMLP_TD_Regressor(hidden_sizes=[512, 256, 128], lr=0.08, batch_size=128, n_epochs=int(spec['epochs']), use_early_stopping=False, val_fraction=0.0, random_state=42, device='cuda:0')
    est.fit(Xf, y_tr); po = est.predict(Xpf)
    with art_p.open('wb') as f: pickle.dump(est, f)
    with art_p.open('rb') as f: er = pickle.load(f)
    pr_arr = er.predict(Xpf)
    res = {'max_abs_diff_um': float(np.max(np.abs(po - pr_arr))), 'elapsed_sec': time.monotonic() - t0}
elif mid == 'SG06':
    from aeon.regression.convolution_based import MultiRocketHydraRegressor
    est = MultiRocketHydraRegressor(n_kernels=8, n_groups=64, n_jobs=16, random_state=42)
    est.fit(X_raw[:, None, :], y_tr); po = est.predict(Xp_raw[:, None, :])
    with art_p.open('wb') as f: pickle.dump(est, f)
    with art_p.open('rb') as f: er = pickle.load(f)
    pr_arr = er.predict(Xp_raw[:, None, :])
    res = {'max_abs_diff_um': float(np.max(np.abs(po - pr_arr))), 'elapsed_sec': time.monotonic() - t0}
elif mid == 'FM03':
    import torch
    from tabicl import TabICLRegressor
    def _ctx():
        r = TabICLRegressor(n_estimators=16, batch_size=1, offload_mode='cpu', use_amp='auto', use_fa3=False, random_state=42, model_path=spec['ckpt_path'], allow_auto_download=False, device='cuda')
        r.fit(X_raw, y_tr)
        return r.predict(Xp_raw), r.predict(Xp_raw)
    a1, a2 = _ctx(); gc.collect(); torch.cuda.empty_cache()
    b1, b2 = _ctx(); gc.collect(); torch.cuda.empty_cache()
    max_diff = float(max(np.max(np.abs(a1 - a2)), np.max(np.abs(b1 - b2)), np.max(np.abs(a1 - b1)), np.max(np.abs(a2 - b2))))
    res = {'max_abs_diff_um': max_diff, 'elapsed_sec': time.monotonic() - t0}
(out_dir / f'{jid}_result.json').write_text(json.dumps(res, indent=2), encoding='utf-8')
