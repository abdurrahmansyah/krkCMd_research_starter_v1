"""Run 22 (M07D): Resource Feasibility, Readiness Matrix & Execution Manifest Freeze."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd
import yaml

M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07CR_DIR = ROOT / "reports" / "runs" / "M07CR_20261201_161551_DESKTOP-CQB09OU"
M07D_DIR = sorted((ROOT / "reports" / "runs").glob("M07D_*"))[-1]


def main() -> None:
    sr_dir = M07D_DIR / "synthetic_readiness"
    sr_dir.mkdir(parents=True, exist_ok=True)

    # Historical timings from M07B (AU04) and M07C-R (HY03)
    res_b = pd.read_csv(M07B_DIR / "resource_logs" / "M07B_RESOURCE_USAGE.csv")
    res_cr = pd.read_csv(M07CR_DIR / "resource_logs" / "M07CR_RESOURCE_USAGE.csv")

    b_mean = res_b.groupby(["model_id", "representation_code", "augmentation_code"])["elapsed_sec"].mean().to_dict()
    cr_mean = res_cr.groupby("variant_id")["runner_elapsed_sec"].mean().to_dict()

    est_map = {
        "ML01__RP05__CD01": float(b_mean[("ML01", "RP05", "AU04")]),
        "ML05__RP05__CD01": float(b_mean[("ML05", "RP05", "AU04")]),
        "DL03__RP05__CD01": float(b_mean[("DL03", "RP05", "AU04")]),
        "HY03_SINGLE_RAW__CD01": float(cr_mean["HY03-V02"]),
        "HY03_DUAL_CONCAT__CD01": float(cr_mean["HY03-V05"]),
        "HY03_SINGLE_RAW__AU04_UM01": 0.55 * float(cr_mean["HY03-V02"]),
        "HY03_DUAL_CONCAT__AU04_UM01": 0.55 * float(cr_mean["HY03-V05"]),
    }

    var_df = pd.read_csv(M07D_DIR / "configurations" / "M07D_AUTHORIZED_VARIANT_REGISTER.csv")
    feas_rows, ready_rows = [], []
    tot_est = 0.0
    for _, r in var_df.iterrows():
        vid = r["variant_id"]
        elig = r["eligibility_status"]
        if elig != "READY":
            feas_rows.append({"variant_id": vid, "est_per_fold_sec": None, "est_3fold_sec": None, "feasible": False, "status": elig})
            ready_rows.append({"variant_id": vid, "schedule_eligibility": elig, "resource_feasibility": elig, "final_eligibility": elig})
        else:
            est_f = est_map[vid] * 1.25  # 25% headroom
            tot_est += est_f * 3.0
            ok = est_f < 1800.0
            feas_rows.append({"variant_id": vid, "est_per_fold_sec": est_f, "est_3fold_sec": est_f * 3.0, "feasible": ok, "status": "FEASIBLE" if ok else "BLOCKED_RESOURCE_PLAN"})
            ready_rows.append({"variant_id": vid, "schedule_eligibility": "ELIGIBLE", "resource_feasibility": "FEASIBLE", "final_eligibility": "READY"})

    pd.DataFrame(feas_rows).to_csv(sr_dir / "M07D_RESOURCE_FEASIBILITY_MATRIX.csv", index=False)
    pd.DataFrame(ready_rows).to_csv(sr_dir / "M07D_SYNTHETIC_READINESS_MATRIX.csv", index=False)

    (M07D_DIR / "preflight" / "M07D_ATTEMPT_IDENTITY_AND_RESUME_CONTRACT.md").write_text(
        "# M07D Attempt Identity & Resume Contract\n\nExclusive `attempt_001` per `(variant_id, fold_id)` enforced by SQLite `UNIQUE(variant_id, fold_id)` constraint in `m07d_budget.sqlite`. No automatic retry on failed slots.\n",
        encoding="utf-8",
    )
    manifest = {
        "run_id": M07D_DIR.name,
        "eligible_variants": [r["variant_id"] for r in ready_rows if r["final_eligibility"] == "READY"],
        "blocked_variants": [r["variant_id"] for r in ready_rows if r["final_eligibility"] != "READY"],
        "max_eligible_fits": 21,
        "per_attempt_sec": 1800.0,
        "cumulative_sec": 21600.0,
        "projected_cum_sec_with_25pct_headroom": round(tot_est, 2),
    }
    (M07D_DIR / "preflight" / "M07D_EXECUTION_MANIFEST.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
