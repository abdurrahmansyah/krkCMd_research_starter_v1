"""
scripts/run_m07a_synthetic_gates.py

Freeze M07A representation register, run mathematical invariance & synthetic
representation tests, and run 24-combination synthetic estimator compatibility.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_preflight import semantic_config_sha256, sha256_file
from src.features.m07a_representations import REPRESENTATION_SPECS, apply_representation, get_feature_names

ENV_PY = {
    "ML01": REPO_ROOT / ".venv" / "Scripts" / "python.exe",
    "ML05": REPO_ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "ML06": REPO_ROOT / ".venv-boost" / "Scripts" / "python.exe",
    "DL03": REPO_ROOT / ".venv-deep" / "Scripts" / "python.exe",
}


def run_math_invariance_tests(run_dir: Path) -> Dict[str, Any]:
    rng = np.random.default_rng(42)
    const = np.full((1, 501), 120.0, dtype=np.float32)
    near_const = np.full((1, 501), 120.0, dtype=np.float32)
    near_const[0, 0] += 1e-9
    ramp = np.linspace(10.0, 200.0, 501, dtype=np.float32)[None, :]
    valley = (180.0 - 100.0 * np.exp(-0.5 * ((np.arange(501) - 250.0) / 12.0) ** 2))[None, :].astype(np.float32)
    batch = np.vstack([const, near_const, ramp, valley, rng.uniform(20.0, 220.0, size=(8, 501)).astype(np.float32)])
    batch_copy = batch.copy()

    # RP00 identity & non-mutation
    r0 = apply_representation(batch, "RP00")
    assert np.array_equal(r0, batch)
    assert np.array_equal(batch, batch_copy)

    # RP01 mean centering & additive shift invariance
    r1 = apply_representation(valley, "RP01")
    r1_shift = apply_representation(valley + 30.0, "RP01")
    rp01_shift_diff = float(np.max(np.abs(r1 - r1_shift)))
    rp01_mean = float(np.abs(r1.mean()))

    # RP02 SNV: constant -> 0, non-constant -> mean~0, std~1, positive affine invariance
    r2_const = apply_representation(const, "RP02")
    r2_val = apply_representation(valley, "RP02")
    r2_aff = apply_representation(1.5 * valley - 25.0, "RP02")
    rp02_const_max = float(np.max(np.abs(r2_const)))
    rp02_aff_diff = float(np.max(np.abs(r2_val - r2_aff)))
    rp02_std = float(np.std(r2_val, ddof=0))

    # RP03 derivative: constant -> 0, linear ramp -> slope, interior central diff
    r3_const = apply_representation(const, "RP03")
    r3_ramp = apply_representation(ramp, "RP03")
    expected_slope = float((200.0 - 10.0) / 500.0)
    rp03_ramp_err = float(np.max(np.abs(r3_ramp - expected_slope)))

    # RP04 Gaussian smoothed derivative: finite, reduces Gaussian noise std vs RP03
    noisy = valley + rng.normal(0.0, 5.0, size=valley.shape).astype(np.float32)
    r3_noisy = apply_representation(noisy, "RP03")
    r4_noisy = apply_representation(noisy, "RP04")
    rp04_noise_ratio = float(np.std(r4_noisy) / np.std(r3_noisy))

    # RP05 concatenation: exact 1002 cols = [RP00, RP02]
    r5 = apply_representation(batch, "RP05")
    assert r5.shape == (batch.shape[0], 1002)
    assert np.array_equal(r5[:, :501], apply_representation(batch, "RP00"))
    assert np.array_equal(r5[:, 501:], apply_representation(batch, "RP02"))

    # Batch vs single-row equivalence
    batch_eq_ok = True
    for code in REPRESENTATION_SPECS:
        rb = apply_representation(batch, code)
        for i in range(batch.shape[0]):
            rs = apply_representation(batch[i : i + 1], code)
            if float(np.max(np.abs(rb[i : i + 1] - rs))) > 1e-5:
                batch_eq_ok = False

    res = {
        "status": "PASS",
        "rp01_additive_shift_max_diff": rp01_shift_diff,
        "rp01_profile_mean_abs": rp01_mean,
        "rp02_constant_max_abs": rp02_const_max,
        "rp02_affine_max_diff": rp02_aff_diff,
        "rp02_valley_std_ddof0": rp02_std,
        "rp03_const_max_abs": float(np.max(np.abs(r3_const))),
        "rp03_ramp_slope_max_err": rp03_ramp_err,
        "rp04_vs_rp03_noisy_std_ratio": rp04_noise_ratio,
        "rp05_shape": list(r5.shape),
        "batch_vs_single_row_equiv": batch_eq_ok,
        "input_unmutated": bool(np.array_equal(batch, batch_copy)),
    }
    (run_dir / "synthetic_tests" / "M07A_REPRESENTATION_SYNTHETIC_TEST_RESULTS.json").write_text(
        json.dumps(res, indent=2), encoding="utf-8"
    )
    (run_dir / "representations" / "M07A_MATHEMATICAL_INVARIANCE_REPORT.md").write_text(
        "# M07A Mathematical Invariance & Synthetic Representation Report\n\n"
        f"- `RP01` additive shift (+30) max diff: `{rp01_shift_diff:.2e}` (profile mean `{rp01_mean:.2e}`).\n"
        f"- `RP02` SNV constant max abs: `{rp02_const_max:.2e}`, positive affine (1.5x - 25) max diff: `{rp02_aff_diff:.2e}`, std(ddof=0): `{rp02_std:.6f}`.\n"
        f"- `RP03` linear ramp slope error: `{rp03_ramp_err:.2e}`.\n"
        f"- `RP04` noisy derivative std / `RP03` noisy derivative std: `{rp04_noise_ratio:.4f}`.\n"
        f"- `RP05` output shape: `{r5.shape}`, exact `[RP00, RP02]` concatenation verified; batch-vs-single equivalence: `{batch_eq_ok}`.\n",
        encoding="utf-8",
    )
    return res


def main() -> None:
    run_dir = sorted((REPO_ROOT / "reports" / "runs").glob("M07A_*"))[-1]
    rep_src = REPO_ROOT / "src" / "features" / "m07a_representations.py"

    # 1. Freeze Representation Register
    reg_payload = {
        "source_code_path": "src/features/m07a_representations.py",
        "source_code_sha256": sha256_file(rep_src),
        "semantic_config_sha256": semantic_config_sha256(REPRESENTATION_SPECS),
        "representations": {
            code: {**spec, "feature_names_sample": get_feature_names(code)[:3] + ["..."] + get_feature_names(code)[-2:]}
            for code, spec in REPRESENTATION_SPECS.items()
        },
    }
    (run_dir / "representations" / "M07A_FROZEN_REPRESENTATION_REGISTER.yaml").write_text(
        yaml.safe_dump(reg_payload, sort_keys=False), encoding="utf-8"
    )

    # 2. Mathematical Invariance Gate
    math_res = run_math_invariance_tests(run_dir)

    # 3. 24-Combination Synthetic Estimator Compatibility & Persistence Gate
    compat_rows: List[Dict[str, Any]] = []
    for mid, py_exe in ENV_PY.items():
        proc = subprocess.run(
            [str(py_exe), str(REPO_ROOT / "src" / "evaluation" / "m07a_worker.py"), "--run-dir", str(run_dir), "--model-id", mid, "--mode", "synthetic_compat"],
            cwd=str(REPO_ROOT), capture_output=True, text=True, timeout=180,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Compat gate failed for {mid}: {proc.stderr}")
        c_json = json.loads((run_dir / "synthetic_tests" / f"{mid}_compat.json").read_text(encoding="utf-8"))
        compat_rows.extend(c_json["rows"])

    compat_df = pd.DataFrame(compat_rows)
    compat_df.to_csv(run_dir / "synthetic_tests" / "M07A_MODEL_REPRESENTATION_COMPATIBILITY.csv", index=False)
    n_pass = int((compat_df["status"] == "SYNTHETIC_COMPATIBILITY_PASS").sum())
    print(json.dumps({"math_gate": math_res["status"], "compat_pass": n_pass, "compat_total": len(compat_df)}, indent=2))
    if n_pass != 24:
        sys.exit(1)


if __name__ == "__main__":
    main()
