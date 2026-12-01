"""Run 21 (M07C-R) Monitored Scientific Controller: 18 Grouped HY03 Fits & 16-Point Atomic Acceptance Gate."""

from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import yaml

from scripts.resource_policy import run_monitored_subprocess

ARCHITECTURE_VERSION = "HY03_v1.1_DeterministicEquivalentPooling"
HY03_VARIANT_SPECS = {
    "HY03-V01": {"architecture_id": "HY03_SINGLE_RAW", "stream_mode": "raw", "augmentation_code": "AU00"},
    "HY03-V02": {"architecture_id": "HY03_SINGLE_RAW", "stream_mode": "raw", "augmentation_code": "AU04"},
    "HY03-V03": {"architecture_id": "HY03_SINGLE_SNV", "stream_mode": "snv", "augmentation_code": "AU04"},
    "HY03-V04": {"architecture_id": "HY03_DUAL_CONCAT", "stream_mode": "dual_concat", "augmentation_code": "AU00"},
    "HY03-V05": {"architecture_id": "HY03_DUAL_CONCAT", "stream_mode": "dual_concat", "augmentation_code": "AU04"},
    "HY03-V06": {"architecture_id": "HY03_DUAL_GATED", "stream_mode": "dual_gated", "augmentation_code": "AU04"},
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()

M07A_DIR = ROOT / "reports" / "runs" / "M07A_20261201_092725_DESKTOP-CQB09OU"
M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07C_DIR = ROOT / "reports" / "runs" / "M07C_20261201_154448_DESKTOP-CQB09OU"
M07CR_DIR = sorted((ROOT / "reports" / "runs").glob("M07CR_*"))[-1]

RAW_CSV = ROOT / "data" / "raw" / "krkCMd_table.csv"
M05_INNER_CV = ROOT / "reports" / "runs" / "M05_20261127_212657_DESKTOP-CQB09OU" / "splits" / "M05_INNER_CV_MANIFEST.csv"
PY_DEEP = ROOT / ".venv-deep" / "Scripts" / "python.exe"

MAX_ATTEMPTS = 18
PER_ATTEMPT_SEC = 1800
CUMULATIVE_SEC = 32400.0


def verify_prerequisites() -> None:
    eq = json.loads((M07CR_DIR / "equivalence_tests" / "M07CR_POOLING_EQUIVALENCE_GATE.json").read_text(encoding="utf-8"))
    assert eq["gate"] == "PASS", f"Pooling equivalence gate not PASS: {eq['gate']}"
    rd = pd.read_csv(M07CR_DIR / "synthetic_tests" / "M07CR_SYNTHETIC_READINESS_MATRIX.csv")
    assert len(rd) == 6 and bool((rd["status"] == "SYNTHETIC_READY").all()), "Not all variants SYNTHETIC_READY"
    fs = pd.read_csv(M07CR_DIR / "synthetic_profiling" / "M07CR_RESOURCE_FEASIBILITY_MATRIX.csv")
    assert len(fs) == 6 and bool((fs["resource_status"] == "PROFILE_COMPLETE").all()), "Resource feasibility incomplete"


def prepare_isolated_fold_inputs() -> dict:
    # Copy verified data identity tables from M07C into M07CR
    for sub, pat in [
        ("splits", "*.csv"), ("splits", "*.json"),
        ("augmentation_references", "*.csv"), ("augmentation_references", "*.json"),
        ("evaluation_references", "*.csv"), ("evaluation_references", "*.json"),
        ("inherited_baselines", "*.csv"), ("inherited_baselines", "*.json"),
    ]:
        (M07CR_DIR / sub).mkdir(parents=True, exist_ok=True)
        for src in (M07C_DIR / sub).glob(pat):
            (M07CR_DIR / sub / src.name.replace("M07C_", "M07CR_")).write_bytes(src.read_bytes())

    raw_df = pd.read_csv(RAW_CSV)
    x_cols = [f"x{i}" for i in range(1, 502)]
    X_all = raw_df[x_cols].to_numpy(dtype=np.float32)
    y_all = raw_df["MANwidth"].to_numpy(dtype=np.float64)
    cv_df = pd.read_csv(M05_INNER_CV)

    fold_inputs = {}
    iso_dir = M07CR_DIR / "execution" / "isolated_inputs"
    iso_dir.mkdir(parents=True, exist_ok=True)
    for k in [0, 1, 2]:
        trn_ids = cv_df[cv_df["inner_fold"] != k].sort_values("source_row_id")["source_row_id"].to_numpy(dtype=np.int64)
        val_ids = cv_df[cv_df["inner_fold"] == k].sort_values("source_row_id")["source_row_id"].to_numpy(dtype=np.int64)

        au00_npz = iso_dir / f"fold_{k}_AU00_train.npz"
        np.savez(au00_npz, X_train=X_all[trn_ids], y_train=y_all[trn_ids], source_row_id=trn_ids)

        ev_npz = iso_dir / f"fold_{k}_eval_targets.npz"
        np.savez(ev_npz, source_row_id=val_ids, y_true_um=y_all[val_ids])

        au04_npz = M07B_DIR / "authorized_data" / f"fold_{k}_AU04_expanded.npz"
        assert au04_npz.is_file(), f"Missing AU04 npz: {au04_npz}"
        fold_inputs[k] = {"AU00": au00_npz, "AU04": au04_npz, "eval_targets": ev_npz}

    manifest = {
        "run_id": M07CR_DIR.name,
        "architecture_version": ARCHITECTURE_VERSION,
        "variants": list(HY03_VARIANT_SPECS.keys()),
        "max_attempts": MAX_ATTEMPTS,
        "per_attempt_sec": PER_ATTEMPT_SEC,
        "cumulative_sec": CUMULATIVE_SEC,
        "schedule": "Fold 0..2 x HY03-V01..V06",
    }
    (M07CR_DIR / "preflight" / "M07CR_EXECUTION_MANIFEST.yaml").write_text(
        yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8"
    )
    return fold_inputs


def main() -> None:
    verify_prerequisites()
    fold_inputs = prepare_isolated_fold_inputs()

    budget_path = M07CR_DIR / "execution" / "M07CR_SCIENTIFIC_BUDGET_LEDGER.csv"
    attempt_rows = []
    gate_rows = []
    wr_rows = []
    art_inv = {}
    rel_rows = []
    res_rows = []
    comp_map = {vid: {"completed_folds": 0, "completed_evals": 0, "rows": 0} for vid in HY03_VARIANT_SPECS}

    used_sec = 0.0
    consumed = 0

    for k in [0, 1, 2]:
        for vid, spec in HY03_VARIANT_SPECS.items():
            att_id = "attempt_001"
            att_dir = M07CR_DIR / "execution" / vid / f"fold_{k}" / att_id
            wres_p = att_dir / "worker_result.json"

            # Safe resume: accept ONLY if all 16 points already verified
            if wres_p.is_file() and (att_dir / "runner_result.json").is_file():
                wr_prev = json.loads(wres_p.read_text(encoding="utf-8"))
                rr_prev = json.loads((att_dir / "runner_result.json").read_text(encoding="utf-8"))
                art_p = Path(wr_prev.get("artifact_path", ""))
                pred_p = Path(wr_prev.get("pred_path", ""))
                art_ok = art_p.is_file() and sha256_file(art_p) == wr_prev.get("artifact_sha256")
                pred_ok = pred_p.is_file() and sha256_file(pred_p) == wr_prev.get("pred_sha256")
                rc_ok = (rr_prev.get("returncode") == 0) and (not rr_prev.get("suspend_detected", False))
                rel_ok = (wr_prev.get("reload_status") == "PASS") and (float(wr_prev.get("reload_max_abs_diff_um", 999.0)) <= 1e-5)
                cond_ok = wr_prev.get("conditions_completed") == 17 and wr_prev.get("epochs_completed") == 100
                accepted = bool(wr_prev.get("status") == "COMPLETE" and rc_ok and art_ok and pred_ok and rel_ok and cond_ok)
                if accepted:
                    elapsed = float(rr_prev.get("elapsed_sec", 0.0))
                    consumed += 1
                    used_sec += elapsed
                    attempt_rows.append({
                        "run_id": M07CR_DIR.name, "variant_id": vid, "fold_id": k, "attempt_id": att_id,
                        "epochs_completed": wr_prev.get("epochs_completed", 0),
                        "optimizer_steps": wr_prev.get("optimizer_steps", 0),
                        "monotonic_elapsed_sec": elapsed,
                        "worker_status": wr_prev.get("status", "FAILED"),
                        "runner_status": rr_prev.get("status", "UNKNOWN"),
                        "exit_code": rr_prev.get("returncode", -1),
                        "watchdog_suspend_detected": rr_prev.get("suspend_detected", False),
                        "acceptance_status": "ACCEPTED",
                    })
                    gate_rows.append({
                        "variant_id": vid, "fold_id": k, "rc_ok": rc_ok, "art_ok": art_ok,
                        "pred_ok": pred_ok, "rel_ok": rel_ok, "cond_ok": cond_ok, "accepted": True,
                    })
                    wr_rows.append({
                        "variant_id": vid, "fold_id": k, "worker_status": wr_prev.get("status"),
                        "runner_status": rr_prev.get("status"), "exit_code": rr_prev.get("returncode"),
                        "peak_rss_mb": (rr_prev.get("peak_rss_bytes") or 0) / (1024 ** 2),
                        "peak_gpu_used_mb": rr_prev.get("peak_gpu_used_mb"),
                    })
                    art_inv[f"{vid}__fold_{k}"] = {
                        "path": str(art_p), "sha256": wr_prev["artifact_sha256"],
                        "full_state_sha256": wr_prev["full_state_sha256"],
                        "size_bytes": art_p.stat().st_size,
                    }
                    rel_rows.append({
                        "variant_id": vid, "fold_id": k, "artifact_sha256": wr_prev["artifact_sha256"],
                        "max_abs_diff_um": wr_prev["reload_max_abs_diff_um"], "reload_status": "PASS",
                    })
                    res_rows.append({
                        "variant_id": vid, "fold_id": k,
                        "train_sec": wr_prev["train_sec"], "save_sec": wr_prev["save_sec"],
                        "reload_sec": wr_prev["reload_sec"], "inf_sec": wr_prev["inf_sec"],
                        "total_sec": wr_prev["total_sec"], "runner_elapsed_sec": elapsed,
                        "peak_cuda_alloc_mb": wr_prev["peak_cuda_alloc_mb"],
                        "peak_cuda_res_mb": wr_prev["peak_cuda_res_mb"],
                        "peak_rss_mb": (rr_prev.get("peak_rss_bytes") or 0) / (1024 ** 2),
                    })
                    comp_map[vid]["completed_folds"] += 1
                    comp_map[vid]["completed_evals"] += 17
                    comp_map[vid]["rows"] += int(wr_prev["prediction_rows"])
                    print(f"[RESUME VERIFIED] {vid} fold_{k}")
                    continue

            if consumed >= MAX_ATTEMPTS or used_sec >= CUMULATIVE_SEC:
                raise RuntimeError(f"Budget ceiling reached: consumed={consumed}, used_sec={used_sec}")

            consumed += 1
            aug_code = spec["augmentation_code"]
            cmd = [
                str(PY_DEEP),
                str(ROOT / "scripts" / "m07cr_worker.py"),
                "--run-dir", str(M07CR_DIR),
                "--m07a-dir", str(M07A_DIR),
                "--variant-id", vid,
                "--fold-id", str(k),
                "--attempt-id", att_id,
                "--train-npz", str(fold_inputs[k][aug_code]),
                "--eval-targets-npz", str(fold_inputs[k]["eval_targets"]),
            ]
            print(f"[LAUNCH {consumed}/18] {vid} fold_{k} ({aug_code}) ...")
            r = run_monitored_subprocess(
                cmd,
                cwd=str(ROOT),
                timeout_sec=PER_ATTEMPT_SEC,
                monitor_gpu=True,
            )
            att_dir.mkdir(parents=True, exist_ok=True)
            (att_dir / "runner_result.json").write_text(
                json.dumps({k2: v2 for k2, v2 in r.items() if k2 not in {"stdout", "stderr"}}, indent=2, default=str),
                encoding="utf-8",
            )
            if r.get("stdout"):
                (att_dir / "runner_stdout.log").write_text(r["stdout"], encoding="utf-8")
            if r.get("stderr"):
                (att_dir / "runner_stderr.log").write_text(r["stderr"], encoding="utf-8")
            elapsed = float(r.get("elapsed_sec", 0.0))
            used_sec += elapsed

            # Atomic 16-point acceptance gate
            wdata = json.loads(wres_p.read_text(encoding="utf-8")) if wres_p.is_file() else {}
            art_p = Path(wdata.get("artifact_path", ""))
            pred_p = Path(wdata.get("pred_path", ""))
            art_ok = art_p.is_file() and sha256_file(art_p) == wdata.get("artifact_sha256")
            pred_ok = pred_p.is_file() and sha256_file(pred_p) == wdata.get("pred_sha256")
            rc_ok = (r.get("returncode") == 0) and (not r.get("suspend_detected", False))
            rel_ok = (wdata.get("reload_status") == "PASS") and (float(wdata.get("reload_max_abs_diff_um", 999.0)) <= 1e-5)
            cond_ok = wdata.get("conditions_completed") == 17 and wdata.get("epochs_completed") == 100
            accepted = bool(wdata.get("status") == "COMPLETE" and rc_ok and art_ok and pred_ok and rel_ok and cond_ok)

            attempt_rows.append({
                "run_id": M07CR_DIR.name, "variant_id": vid, "fold_id": k, "attempt_id": att_id,
                "epochs_completed": wdata.get("epochs_completed", 0),
                "optimizer_steps": wdata.get("optimizer_steps", 0),
                "monotonic_elapsed_sec": elapsed,
                "worker_status": wdata.get("status", "FAILED"),
                "runner_status": r.get("status", "UNKNOWN"),
                "exit_code": r.get("returncode", -1),
                "watchdog_suspend_detected": r.get("suspend_detected", False),
                "acceptance_status": "ACCEPTED" if accepted else "REJECTED",
            })
            gate_rows.append({
                "variant_id": vid, "fold_id": k, "rc_ok": rc_ok, "art_ok": art_ok,
                "pred_ok": pred_ok, "rel_ok": rel_ok, "cond_ok": cond_ok, "accepted": accepted,
            })
            wr_rows.append({
                "variant_id": vid, "fold_id": k, "worker_status": wdata.get("status"),
                "runner_status": r.get("status"), "exit_code": r.get("returncode"),
                "peak_rss_mb": (r.get("peak_rss_bytes") or 0) / (1024 ** 2),
                "peak_gpu_used_mb": r.get("peak_gpu_used_mb"),
            })
            if accepted:
                art_inv[f"{vid}__fold_{k}"] = {
                    "path": str(art_p), "sha256": wdata["artifact_sha256"],
                    "full_state_sha256": wdata["full_state_sha256"],
                    "size_bytes": art_p.stat().st_size,
                }
                rel_rows.append({
                    "variant_id": vid, "fold_id": k, "artifact_sha256": wdata["artifact_sha256"],
                    "max_abs_diff_um": wdata["reload_max_abs_diff_um"], "reload_status": "PASS",
                })
                res_rows.append({
                    "variant_id": vid, "fold_id": k,
                    "train_sec": wdata["train_sec"], "save_sec": wdata["save_sec"],
                    "reload_sec": wdata["reload_sec"], "inf_sec": wdata["inf_sec"],
                    "total_sec": wdata["total_sec"], "runner_elapsed_sec": elapsed,
                    "peak_cuda_alloc_mb": wdata["peak_cuda_alloc_mb"],
                    "peak_cuda_res_mb": wdata["peak_cuda_res_mb"],
                    "peak_rss_mb": (r.get("peak_rss_bytes") or 0) / (1024 ** 2),
                })
                comp_map[vid]["completed_folds"] += 1
                comp_map[vid]["completed_evals"] += 17
                comp_map[vid]["rows"] += int(wdata["prediction_rows"])

            pd.DataFrame([{
                "max_attempts": MAX_ATTEMPTS, "consumed_attempts": consumed,
                "max_cumulative_sec": CUMULATIVE_SEC, "used_cumulative_sec": used_sec,
            }]).to_csv(budget_path, index=False)

    pd.DataFrame(attempt_rows).to_csv(M07CR_DIR / "execution" / "M07CR_SCIENTIFIC_ATTEMPT_LEDGER.csv", index=False)
    pd.DataFrame(gate_rows).to_csv(M07CR_DIR / "execution" / "M07CR_SCIENTIFIC_ACCEPTANCE_GATE_RESULTS.csv", index=False)
    pd.DataFrame(wr_rows).to_csv(M07CR_DIR / "execution" / "M07CR_WORKER_RUNNER_RECONCILIATION.csv", index=False)
    (M07CR_DIR / "artifacts" / "M07CR_FITTED_ARTIFACT_INVENTORY.json").write_text(json.dumps(art_inv, indent=2), encoding="utf-8")
    pd.DataFrame(rel_rows).to_csv(M07CR_DIR / "artifacts" / "M07CR_ARTIFACT_RELOAD_REPORT.csv", index=False)
    pd.DataFrame(res_rows).to_csv(M07CR_DIR / "resource_logs" / "M07CR_RESOURCE_USAGE.csv", index=False)
    pd.DataFrame([
        {"variant_id": vid, **vals, "complete": vals["completed_folds"] == 3 and vals["completed_evals"] == 51}
        for vid, vals in comp_map.items()
    ]).to_csv(M07CR_DIR / "execution" / "M07CR_VARIANT_COMPLETENESS.csv", index=False)

    print(json.dumps({"consumed": consumed, "used_sec": round(used_sec, 2), "accepted": sum(1 for g in gate_rows if g["accepted"])}, indent=2))


if __name__ == "__main__":
    main()
