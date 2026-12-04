"""Run 30 (M08B2) Stage D: Bounded Synthetic Executable Readiness (SR01-SR06, m08b2_synthetic_budget.sqlite)."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import time
from typing import Any, Dict, List

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import sha256_file
from src.evaluation.m06_data_and_perturbations import array_sha256
from src.evaluation.m08b2_ledger import M08B2SyntheticBudgetLedger

TIER_S_PROBE = REPO_ROOT / "reports" / "runs" / "M08AF_20261202_141256_DESKTOP-CQB09OU" / "synthetic_data" / "tier_S_probe.npz"
CKPT_PATH = Path.home() / ".cache" / "huggingface" / "hub" / "models--jingang--TabICL" / "snapshots" / "4dcd344ece2c00be9e831fdd35bed57b5ad83e19" / "tabicl-regressor-v2-20260212.ckpt"

SR_JOBS = [
    {"job_id": "SR01", "model_id": "HY03_SINGLE_RAW", "venv": ".venv-deep", "n_rows": 256, "epochs": 5, "tol": 1e-5, "purpose": "Actual HY03 persistence, TargetStandardizer, load_and_verify_hy03 end-to-end"},
    {"job_id": "SR02", "model_id": "ML01", "venv": ".venv", "n_rows": 33612, "epochs": None, "tol": 1e-6, "purpose": "ExtraTrees 33612x1002 RP05 capacity & reload"},
    {"job_id": "SR03", "model_id": "DL03", "venv": ".venv-deep", "n_rows": 33612, "epochs": 5, "tol": 1e-4, "purpose": "RealMLP 33612x1002 RP05 bounded 5-epoch capacity & reload"},
    {"job_id": "SR04", "model_id": "HY03_SINGLE_RAW", "venv": ".venv-deep", "n_rows": 33612, "epochs": 2, "tol": 1e-5, "purpose": "HY03 33612x501 DataLoader 2-epoch capacity & reload"},
    {"job_id": "SR05", "model_id": "SG06", "venv": ".venv-signal-hydra", "n_rows": 16806, "epochs": None, "tol": 1e-4, "purpose": "SG06 16806x501 CPU capacity & reload"},
    {"job_id": "SR06", "model_id": "FM03", "venv": ".venv-foundation", "n_rows": 16806, "epochs": None, "tol": 0.10, "purpose": "FM03 16806x501 CUDA Context A/B capacity & 0.10 um readiness"},
]


def _make_synth_npz(out_npz: Path, n_rows: int, seed_offset: int) -> Dict[str, Any]:
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([42, 80030, 999, seed_offset])))
    X = np.clip(rng.normal(128.0, 35.0, size=(n_rows, 501)), 0.0, 255.0).astype(np.float32)
    y = np.clip(rng.normal(150.0, 80.0, size=(n_rows,)), 0.0, 600.0).astype(np.float64)
    np.savez(out_npz, X_tr_full=X, y_tr_full=y, X_tr_clean=X, y_tr_clean=y)
    return {"path": str(out_npz), "x_sha256": array_sha256(X), "y_sha256": array_sha256(y), "n_rows": n_rows}


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08B2_RUN.txt").read_text(encoding="utf-8").strip())
    sr_dir = run_dir / "synthetic_readiness"
    sr_dir.mkdir(parents=True, exist_ok=True)

    with np.load(TIER_S_PROBE) as d:
        probe_x_sha = array_sha256(np.ascontiguousarray(d["X_probe"], dtype=np.float32))

    pd.DataFrame(SR_JOBS).to_csv(sr_dir / "M08B2_SYNTHETIC_JOB_REGISTER.csv", index=False)
    ledger = M08B2SyntheticBudgetLedger(sr_dir / "m08b2_synthetic_budget.sqlite", run_id=run_dir.name, max_jobs=8, cumulative_cap_sec=3600.0)

    # Lightweight synthetic runner script executed inside each target venv
    runner_py = sr_dir / "_sr_worker.py"
    runner_py.write_text(
        """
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
    mr, stdr, _mr, vinfo = load_and_verify_hy03(art_p, variant_id='HY03-V01', device=dev, expected_mu_train=float(np.mean(y_tr)), expected_sd_train=float(max(np.std(y_tr, ddof=0), 1e-8)))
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
""",
        encoding="utf-8",
    )

    syn_data_manifest = {}
    num_rows = []
    for i, job in enumerate(SR_JOBS):
        jid = job["job_id"]
        data_meta = _make_synth_npz(sr_dir / f"{jid}_data.npz", job["n_rows"], i + 1)
        syn_data_manifest[jid] = data_meta
        spec_p = sr_dir / f"{jid}_spec.json"
        spec_p.write_text(
            json.dumps({**job, "out_dir": str(sr_dir), "data_npz": data_meta["path"], "probe_npz": str(TIER_S_PROBE), "ckpt_path": str(CKPT_PATH)}),
            encoding="utf-8",
        )
        ledger.start_job(jid, model_id=job["model_id"], budget_sec=600.0)
        py_exe = REPO_ROOT / job["venv"] / "Scripts" / "python.exe"
        proc = subprocess.run([str(py_exe), str(runner_py), str(spec_p)], cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=600)
        res_p = sr_dir / f"{jid}_result.json"
        if proc.returncode == 0 and res_p.is_file():
            r = json.loads(res_p.read_text(encoding="utf-8"))
            ok = float(r["max_abs_diff_um"]) <= float(job["tol"])
            el = ledger.finish_job(jid, passed=ok, detail=f"max_diff={r['max_abs_diff_um']:.6g}", elapsed_override=float(r["elapsed_sec"]))
            num_rows.append({"job_id": jid, "model_id": job["model_id"], "n_rows": job["n_rows"], "max_abs_diff_um": r["max_abs_diff_um"], "tolerance_um": job["tol"], "passed": ok, "elapsed_sec": el})
            print(f"[{jid}] PASS={ok} | max_diff={r['max_abs_diff_um']:.6g} um | {el:.2f}s", flush=True)
        else:
            el = ledger.finish_job(jid, passed=False, detail=proc.stderr[-300:])
            num_rows.append({"job_id": jid, "model_id": job["model_id"], "n_rows": job["n_rows"], "max_abs_diff_um": None, "tolerance_um": job["tol"], "passed": False, "elapsed_sec": el})
            print(f"[{jid}] FAILED ({el:.2f}s): {proc.stderr[-200:]}", flush=True)

    ledger.export_tables(sr_dir)
    pd.DataFrame(num_rows).to_csv(sr_dir / "M08B2_SYNTHETIC_NUMERICAL_METRICS.csv", index=False)
    pd.DataFrame(num_rows)[["job_id", "model_id", "elapsed_sec"]].to_csv(sr_dir / "M08B2_SYNTHETIC_RESOURCE_USAGE.csv", index=False)
    (sr_dir / "M08B2_SYNTHETIC_DATA_MANIFEST.json").write_text(json.dumps({"probe_x_sha256": probe_x_sha, "jobs": syn_data_manifest}, indent=2), encoding="utf-8")
    (sr_dir / "M08B2_SYNTHETIC_BUDGET_RECONCILIATION.json").write_text(
        json.dumps({"jobs_completed": len(num_rows), "all_passed": all(r["passed"] for r in num_rows), "total_elapsed_sec": sum(r["elapsed_sec"] for r in num_rows), "cumulative_cap_sec": 3600.0}, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
