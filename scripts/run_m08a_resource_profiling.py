"""Representative Resource Feasibility Profiling on Protocol B Fold 0 for M08A."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.resource_policy import run_monitored_subprocess
from src.evaluation.m06_data_and_perturbations import array_sha256


def main() -> None:
    active = json.loads((REPO_ROOT / "reports" / "runs" / "M08A_ACTIVE_RUN.json").read_text(encoding="utf-8"))
    run_dir = Path(active["run_dir"])
    reg = yaml.safe_load((run_dir / "preflight" / "M08A_AUTHORITATIVE_PIPELINE_REGISTER.yaml").read_text(encoding="utf-8"))
    pipe_map = {p["pipeline_id"]: p for p in reg["pipelines"]}
    aug_reg = yaml.safe_load((run_dir / "data_prep" / "M08A_AUGMENTATION_REGISTER.yaml").read_text(encoding="utf-8"))
    f0_aug = aug_reg["folds"][0]
    eval_df = pd.read_csv(run_dir / "data_prep" / "M08A_EVALUATION_MATRIX_REGISTER.csv")
    f0_clean = eval_df.loc[(eval_df["fold"] == 0) & (eval_df["condition_id"] == "CLEAN")].iloc[0]

    # Representative subset of heavy/critical pipelines
    targets = [
        ("ML01__RP05__AU04", 1.0, 1.0, 1800.0),
        ("ML05__RP05__AU04", 1.0, 1.0, 1800.0),
        ("DL03__RP05__AU04", 5.0 / 140.0, 1.0, 1800.0),
        ("DL04__RP00__AU00", 3.0 / 80.0, 1.0, 1800.0),
        ("DL05__RP00__AU00", 5.0 / 100.0, 1.0, 1800.0),
        ("SG04__RP00__AU00", 3.0 / 50.0, 1.0, 1800.0),
        ("SG06__RP00__AU00", 1.0, 1.0, 1800.0),
        ("FM03__RP00__AU00", 1.0, 17.0 / 1.0, 7200.0),
        ("HY03_DUAL_CONCAT__RP05__AU04", 5.0 / 100.0, 1.0, 1800.0),
    ]

    rows = []
    blocked_pids = {}

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for pid, tr_scale, inf_scale, budget_sec in targets:
            p = pipe_map[pid]
            mid = p["model_id"]
            py_exe = REPO_ROOT / p["env_name"] / "Scripts" / "python.exe"
            cfg = dict(p["config"])
            if mid == "DL03":
                cfg["n_epochs"] = 5
            elif mid == "DL04":
                cfg["max_epochs"] = 3
            elif mid == "DL05":
                cfg["max_epochs"] = 5
            elif mid == "SG04":
                cfg["n_epochs"] = 3
            elif mid == "HY03_DUAL_CONCAT":
                cfg["epochs"] = 5

            is_aug = p["augmentation"] != "AU00"
            tr_npz = run_dir / "data_prep" / "folds" / ("fold_0_train_AU04.npz" if is_aug else "fold_0_train_clean.npz")
            exp_x = f0_aug["full_2x_array_sha256"] if is_aug else f0_aug["clean_array_sha256"]
            exp_y = f0_aug["y_2x_sha256"] if is_aug else f0_aug["y_clean_sha256"]
            val_npz = run_dir / f0_clean["npz_path"]

            art_ext = ".pt" if p["artifact_type"].endswith("_pt") else (".npz" if mid == "FM03" else ".pkl")
            art_path = tmp / f"{pid}{art_ext}"
            tw_json = tmp / f"{pid}_tw.json"
            iw_json = tmp / f"{pid}_iw.json"
            tr_spec = tmp / f"{pid}_tr.json"
            tr_spec.write_text(json.dumps({
                "pipeline_id": pid, "model_id": mid, "fold_id": 0,
                "representation": p["representation"], "augmentation": p["augmentation"],
                "epochs": cfg.get("epochs"), "config": cfg, "config_sha256": p["config_sha256"],
                "train_npz_path": str(tr_npz), "probe_npz_path": str(val_npz),
                "expected_fit_pop_hash": exp_x, "expected_fit_y_hash": exp_y,
                "artifact_path": str(art_path), "train_worker_json": str(tw_json),
            }), encoding="utf-8")

            worker_script = "scripts/m08a_foundation_context_worker.py" if mid == "FM03" else "scripts/m08a_training_worker.py"
            mon_gpu = mid in {"DL03", "DL05", "FM03", "HY03_DUAL_CONCAT"}
            tr_res = run_monitored_subprocess(
                [str(py_exe), str(REPO_ROOT / worker_script), "--spec-json", str(tr_spec)],
                cwd=REPO_ROOT, timeout_sec=900, monitor_gpu=mon_gpu,
            )

            inf_elapsed = 0.0
            peak_rss = tr_res.get("peak_rss_bytes") or 0
            peak_vram = tr_res.get("peak_gpu_used_mb") or 0.0
            if tr_res["returncode"] == 0 and tw_json.is_file():
                tw_data = json.loads(tw_json.read_text(encoding="utf-8"))
                inf_spec = tmp / f"{pid}_inf.json"
                inf_spec.write_text(json.dumps({
                    "pipeline_id": pid, "model_id": mid, "fold_id": 0,
                    "representation": p["representation"], "config": cfg,
                    "artifact_path": str(art_path), "expected_artifact_sha256": tw_data["artifact_sha256"],
                    "probe_npz_path": str(val_npz), "y_probe_train": tw_data["y_probe_train"],
                    "reload_probe_csv": str(tmp / f"{pid}_probe.csv"),
                    "eval_matrices": [{
                        "condition_id": "CLEAN",
                        "npz_path": str(val_npz),
                        "array_sha256": f0_clean["array_sha256"],
                        "y_val_sha256": f0_clean["y_val_sha256"],
                        "source_row_id_sha256": f0_clean["source_row_id_sha256"],
                    }],
                    "staged_predictions_parquet": str(tmp / f"{pid}_preds.csv.gz"),
                    "inf_worker_json": str(iw_json),
                }), encoding="utf-8")
                inf_res = run_monitored_subprocess(
                    [str(py_exe), str(REPO_ROOT / "scripts" / "m08a_inference_worker.py"), "--spec-json", str(inf_spec)],
                    cwd=REPO_ROOT, timeout_sec=900, monitor_gpu=mon_gpu,
                )
                inf_elapsed = float(inf_res.get("elapsed_sec", 0.0))
                peak_rss = max(peak_rss, inf_res.get("peak_rss_bytes") or 0)
                peak_vram = max(peak_vram, inf_res.get("peak_gpu_used_mb") or 0.0)

            proj_tr = float(tr_res.get("elapsed_sec", 0.0)) / tr_scale
            proj_inf = inf_elapsed * inf_scale
            proj_total = proj_tr + proj_inf
            peak_gib = peak_rss / (1024 ** 3)
            feasible = (tr_res["returncode"] == 0) and (proj_total <= budget_sec * 0.95) and (peak_gib <= 60.0)
            if not feasible:
                blocked_pids[pid] = f"BLOCKED_RESOURCE_PLAN (proj={proj_total:.1f}s, budget={budget_sec:.1f}s, ram={peak_gib:.2f}GiB)"
            rows.append({
                "pipeline_id": pid,
                "measured_train_sec": round(float(tr_res.get("elapsed_sec", 0.0)), 2),
                "measured_1cond_inf_sec": round(inf_elapsed, 2),
                "projected_full_attempt_sec": round(proj_total, 2),
                "attempt_budget_sec": budget_sec,
                "peak_rss_gib": round(peak_gib, 3),
                "peak_vram_delta_mib": round(peak_vram, 2),
                "feasible": feasible,
            })

    pd.DataFrame(rows).to_csv(run_dir / "synthetic_readiness" / "M08A_RESOURCE_FEASIBILITY_MATRIX.csv", index=False)

    # Update execution manifest if any pipeline is blocked
    man_path = run_dir / "preflight" / "M08A_EXECUTION_MANIFEST.yaml"
    manifest = yaml.safe_load(man_path.read_text(encoding="utf-8"))
    if blocked_pids:
        for t in manifest["tasks"]:
            if t["pipeline_id"] in blocked_pids:
                t["eligible"] = False
                t["ineligible_reason"] = blocked_pids[t["pipeline_id"]]
        man_path.write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")

    print(json.dumps({"profiling": rows, "blocked": blocked_pids}, indent=2))


if __name__ == "__main__":
    main()
