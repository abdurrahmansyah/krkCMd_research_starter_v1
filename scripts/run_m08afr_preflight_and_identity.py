"""Run 27 (M08A-FR) Preflight, Parent Archive Verification, Contracts & Frozen Recovery Manifest."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import socket
import sys
import zipfile

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file

PARENT_M08A_ID = "M08A_20261201_232116_DESKTOP-CQB09OU"
PARENT_M08AR_ID = "M08AR_20261202_105208_DESKTOP-CQB09OU"
PARENT_M08AC_ID = "M08AC_20261202_114234_DESKTOP-CQB09OU"
PARENT_M08AF_ID = "M08AF_20261202_141256_DESKTOP-CQB09OU"

CKPT_PATH = (
    Path.home()
    / ".cache"
    / "huggingface"
    / "hub"
    / "models--jingang--TabICL"
    / "snapshots"
    / "4dcd344ece2c00be9e831fdd35bed57b5ad83e19"
    / "tabicl-regressor-v2-20260212.ckpt"
)

RUN26_ARCHIVES = [
    ("M08AF_review_package.zip", 65, "2d63f70d945d4be30603156e32a5bcbdc238049b3d06627eeca119bf848bf5f3"),
    ("M08AF_execution_evidence.zip", 37, "e8e2ac5628ff3c2a137cd7c923eb9e6bf46d8ac3ca0f185ae1bb306604cd69c4"),
    ("M08AF_synthetic_prediction_evidence.zip", 13, "e688bcea6854f9660bd4604b0d1a388cf055300256cac145d6cd0705885e8283"),
    ("M08AF_historical_readonly_evidence.zip", 17, "bddf5d1b317683910ef1faa90f2e823e292efc214f31546ae14fcea0f1f7a936"),
]

RUN25_ARCHIVES = [
    ("M08AC_review_package.zip", 244, "1145df6624fecaf5602538d920f4538339d66c44d05d0b314ebd8804def11beb"),
    ("M08AC_execution_evidence.zip", 174, "b56f98df0e58d1147a4963c75ed0e79ce46a5b1307929f9f94ed0133e430953d"),
    ("M08AC_prediction_evidence_ML01.zip", 13, "52cd80468ae4ad271255c6fda9cc3f6e9e310818906f7ec38fe1322ef81c62c4"),
    ("M08AC_prediction_evidence_DL03.zip", 4, "d226579f78e815996ae759ee480c07cc5e677967f366e7816aaa795105b9f371"),
]

CONDITIONS = [
    "CLEAN",
    "P01_bright_m20",
    "P02_bright_p20",
    "P03_contrast_08",
    "P04_contrast_12",
    "P05_gnoise_5",
    "P06_gnoise_10",
    "P07_gsmooth_1",
    "P08_bright_m40",
    "P09_bright_p40",
    "P10_contrast_06",
    "P11_gamma_07",
    "P12_gamma_15",
    "P13_illum_grad_20",
    "P14_impulse_002",
    "P15_downsample_4",
    "P16_combined",
]
EXPECTED_FOLD_ROWS = {0: 106182, 1: 109548, 2: 108936}

SUBDIRS = [
    "governance",
    "parent_evidence",
    "corrective_infrastructure",
    "integration_tests",
    "recovery_authorization",
    "recovery_ledger",
    "execution",
    "probe_evidence",
    "prediction_evidence",
    "analysis",
    "figures",
    "notebook",
    "future_planning",
    "verification",
    "handoff",
]


def _verify_archives(specs: list[tuple[str, int, str]]) -> list[dict]:
    rows = []
    for zname, exp_cnt, exp_sha in specs:
        zp = REPO_ROOT / "for_review" / zname
        exists = zp.is_file()
        act_sha = sha256_file(zp) if exists else None
        entry_cnt = None
        if exists:
            with zipfile.ZipFile(zp, "r") as zf:
                entry_cnt = len(zf.namelist())
        rows.append(
            {
                "archive": zname,
                "exists": exists,
                "size_bytes": zp.stat().st_size if exists else None,
                "expected_entries": exp_cnt,
                "actual_entries": entry_cnt,
                "expected_sha256": exp_sha,
                "actual_sha256": act_sha,
                "match": bool(exists and act_sha == exp_sha and entry_cnt == exp_cnt),
            }
        )
    return rows


def main() -> None:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_id = f"M08AFR_{ts}_{host}"
    run_dir = REPO_ROOT / "reports" / "runs" / run_id
    for sub in SUBDIRS:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)

    p_m08a = REPO_ROOT / "reports" / "runs" / PARENT_M08A_ID
    p_m08ar = REPO_ROOT / "reports" / "runs" / PARENT_M08AR_ID
    p_m08ac = REPO_ROOT / "reports" / "runs" / PARENT_M08AC_ID
    p_m08af = REPO_ROOT / "reports" / "runs" / PARENT_M08AF_ID

    for p in (p_m08a, p_m08ar, p_m08ac, p_m08af):
        assert p.is_dir(), f"Missing parent run dir: {p}"

    # 1. Verify Run 26 & Run 25 archives + capture before-env hashes
    r26_rows = _verify_archives(RUN26_ARCHIVES)
    r25_rows = _verify_archives(RUN25_ARCHIVES)
    assert all(r["match"] for r in r26_rows), f"Run 26 archive mismatch: {r26_rows}"
    assert all(r["match"] for r in r25_rows), f"Run 25 archive mismatch: {r25_rows}"

    (run_dir / "parent_evidence" / "M08AFR_PARENT_EVIDENCE_VERIFICATION.json").write_text(
        json.dumps(
            {
                "run_id": run_id,
                "parent_runs": {
                    "M08A": PARENT_M08A_ID,
                    "M08A-R": PARENT_M08AR_ID,
                    "M08A-C": PARENT_M08AC_ID,
                    "M08A-F": PARENT_M08AF_ID,
                },
                "run26_archives": r26_rows,
                "run25_archives": r25_rows,
                "all_match": True,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "verification" / "M08AFR_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_id, "environments": env_before}, indent=2),
        encoding="utf-8",
    )

    # 2. Governance, Run 26 Acceptance Addendum, and Numerical Interpretation Erratum
    (run_dir / "governance" / "M08AFR_RESEARCHER_AUTHORIZATION.md").write_text(
        f"# M08A-FR Researcher Authorization (D-025A–D-025L)\n\n"
        f"- **Run ID:** `{run_id}`\n"
        f"- **Authorized Slots (4 max):** `SG06-F0-SA` (`SG06` fold 0), `FM03-F0-FB`..`FM03-F2-FB` (`FM03` folds 0–2).\n"
        f"- **Caps:** `0` SG06 refits, `6` max FM03 context constructions, `1` SG06 historical replay, `68` fold-condition evals, `430,848` max new predictions.\n"
        f"- **Wall-Clock Caps:** `1,800 s` SG06, `7,200 s`/fold FM03, `23,400 s` cumulative.\n"
        f"- **Stop Gate:** `D-025L` — stop cleanly after integrated Protocol B closure, packaging, and handoff.\n",
        encoding="utf-8",
    )

    (run_dir / "governance" / "M08AFR_RUN26_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        f"# Run 26 (M08A-F) Researcher Acceptance Addendum (`D-025A`)\n\n"
        f"- **Parent Run ID:** `{PARENT_M08AF_ID}`\n"
        f"- **Researcher-Reviewed Status:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`\n"
        f"- **Diagnostic Outcome:** `11/12` synthetic jobs `COMPLETED`, `1/12` (`FM-D06`, disallowed `use_amp=False`) `FAILED` in `13.81 s`; total `796.88 s`; `4` SHA-256 verified ZIPs.\n"
        f"- **Empirical Basis for Run 27:** `SG06` `9/9` synthetic comparisons = `0.000000 µm` max diff; `FM03` Tier R `use_amp=\"auto\"` context reconstruction = `0.063560 µm` max diff.\n",
        encoding="utf-8",
    )

    (run_dir / "governance" / "M08AFR_RUN26_NUMERICAL_INTERPRETATION_ERRATUM.md").write_text(
        "# Run 26 Numerical Interpretation Erratum (`D-025A`)\n\n"
        "- **Subject:** `SG06` fold `0` historical probe discrepancy (`recomputed_max_diff_um = 3.0517578125e-05 µm`).\n"
        "- **Exact IEEE-754 Float32 Analysis:** At prediction magnitude `~72.88937 µm` (`2^6 <= |x| < 2^7`), local Float32 ULP spacing is `2^(6 - 23) = 2^-17 = 7.62939453125e-6 µm`.\n"
        "- **Correction:** `3.0517578125e-05 / 7.62939453125e-6 = 4.0`, i.e., **4 local Float32 ULPs**.\n"
        "- **Implication:** This confirms exact Float32 serialized-model repeatability well inside the Run 27 prospective tolerance `<= 1e-4 µm` (`D-025C`).\n",
        encoding="utf-8",
    )

    # 3. Verify static artifacts, contexts, checkpoint, probes, and 51 label-free eval matrices
    sg06_pkl = p_m08a / "artifacts" / "SG06__RP00__AU00__fold_0.pkl"
    assert sg06_pkl.is_file(), f"Missing {sg06_pkl}"
    sg06_probe_csv = p_m08a / "execution" / "SG06__RP00__AU00" / "fold_0" / "attempt_001" / "reload_probe.csv"
    assert sg06_probe_csv.is_file(), f"Missing {sg06_probe_csv}"

    assert CKPT_PATH.is_file(), f"Missing TabICLv2 checkpoint: {CKPT_PATH}"
    ckpt_size = CKPT_PATH.stat().st_size
    ckpt_sha = sha256_file(CKPT_PATH)

    tier_s_probe = p_m08af / "synthetic_data" / "tier_S_probe.npz"
    assert tier_s_probe.is_file(), f"Missing {tier_s_probe}"
    tier_s_sha = sha256_file(tier_s_probe)

    fm03_ctx_info = {}
    for f in (0, 1, 2):
        ctx_p = p_m08a / "contexts" / f"FM03__RP00__AU00__fold_{f}.npz"
        assert ctx_p.is_file(), f"Missing {ctx_p}"
        with np.load(ctx_p) as d:
            keys = sorted(d.files)
            x_shape = list(d["X_tr_full"].shape)
            y_shape = list(d["y_tr_full"].shape)
            cfg_json = str(d["config_json"].item()) if "config_json" in d.files else "{}"
        fm03_ctx_info[str(f)] = {
            "path": str(ctx_p),
            "sha256": sha256_file(ctx_p),
            "size_bytes": ctx_p.stat().st_size,
            "keys": keys,
            "X_tr_full_shape": x_shape,
            "y_tr_full_shape": y_shape,
            "config_json": cfg_json,
        }

    eval_matrix_rows = []
    eval_dir = p_m08ac / "worker_inputs" / "eval_label_free"
    for f in (0, 1, 2):
        for cond in CONDITIONS:
            ep = eval_dir / f"fold_{f}__{cond}.npz"
            assert ep.is_file(), f"Missing label-free eval matrix: {ep}"
            with np.load(ep) as d:
                keys = sorted(d.files)
                for forbidden in ("y", "y_true", "target", "label", "width_um"):
                    assert forbidden not in keys, f"Label leakage in {ep}: {keys}"
                n_rows = int(d[keys[0]].shape[0])
            eval_matrix_rows.append(
                {
                    "fold_id": f,
                    "condition": cond,
                    "path": str(ep),
                    "keys": keys,
                    "n_rows": n_rows,
                    "sha256": sha256_file(ep),
                }
            )
    for f in (0, 1, 2):
        total_f = sum(r["n_rows"] for r in eval_matrix_rows if r["fold_id"] == f)
        assert total_f == EXPECTED_FOLD_ROWS[f], f"Fold {f} rows mismatch: {total_f} != {EXPECTED_FOLD_ROWS[f]}"

    # 4. Freeze Authorization Allowlist, Numerical Contracts, Probe Manifest, Feasibility & Frozen Manifest
    allowlist = {
        "run_id": run_id,
        "decision_ref": ["D-025B", "D-025C", "D-025D", "D-025F"],
        "allowed_slots": [
            {
                "slot_id": "SG06-F0-SA",
                "pipeline_id": "SG06__RP00__AU00",
                "model_id": "SG06",
                "fold_id": 0,
                "recovery_mode": "ARTIFACT_RELOAD",
                "venv": ".venv-signal-hydra",
                "max_refits": 0,
                "max_context_constructions": 0,
                "max_historical_replays": 1,
                "expected_eval_conditions": 17,
                "expected_predictions": 106182,
                "wall_clock_cap_s": 1800,
            },
            {
                "slot_id": "FM03-F0-FB",
                "pipeline_id": "FM03__RP00__AU00",
                "model_id": "FM03",
                "fold_id": 0,
                "recovery_mode": "EXACT_CONTEXT_RECONSTRUCTION_OPTION_FB",
                "venv": ".venv-foundation",
                "max_refits": 0,
                "max_context_constructions": 2,
                "max_historical_replays": 0,
                "expected_eval_conditions": 17,
                "expected_predictions": 106182,
                "wall_clock_cap_s": 7200,
            },
            {
                "slot_id": "FM03-F1-FB",
                "pipeline_id": "FM03__RP00__AU00",
                "model_id": "FM03",
                "fold_id": 1,
                "recovery_mode": "EXACT_CONTEXT_RECONSTRUCTION_OPTION_FB",
                "venv": ".venv-foundation",
                "max_refits": 0,
                "max_context_constructions": 2,
                "max_historical_replays": 0,
                "expected_eval_conditions": 17,
                "expected_predictions": 109548,
                "wall_clock_cap_s": 7200,
            },
            {
                "slot_id": "FM03-F2-FB",
                "pipeline_id": "FM03__RP00__AU00",
                "model_id": "FM03",
                "fold_id": 2,
                "recovery_mode": "EXACT_CONTEXT_RECONSTRUCTION_OPTION_FB",
                "venv": ".venv-foundation",
                "max_refits": 0,
                "max_context_constructions": 2,
                "max_historical_replays": 0,
                "expected_eval_conditions": 17,
                "expected_predictions": 108936,
                "wall_clock_cap_s": 7200,
            },
        ],
        "global_caps": {
            "max_slots": 4,
            "max_sg06_refits": 0,
            "max_fm03_context_constructions": 6,
            "max_sg06_historical_replays": 1,
            "max_fold_condition_evals": 68,
            "max_new_predictions": 430848,
            "cumulative_wall_clock_cap_s": 23400,
            "auto_retries_allowed": 0,
        },
    }
    (run_dir / "recovery_authorization" / "M08AFR_AUTHORIZATION_ALLOWLIST.json").write_text(
        json.dumps(allowlist, indent=2), encoding="utf-8"
    )

    sg06_contract = {
        "model_id": "SG06",
        "slot_id": "SG06-F0-SA",
        "artifact_path": str(sg06_pkl),
        "artifact_sha256": sha256_file(sg06_pkl),
        "prospective_tolerance_um": 1e-4,
        "probe_protocol": "Load A vs Load B on predefined 64-row synthetic probe + 1 historical replay vs M08A fold 0 reload_probe.csv",
        "historical_replay_reference_csv": str(sg06_probe_csv),
        "historical_replay_reference_sha256": sha256_file(sg06_probe_csv),
    }
    (run_dir / "recovery_authorization" / "M08AFR_SG06_NUMERICAL_CONTRACT.json").write_text(
        json.dumps(sg06_contract, indent=2), encoding="utf-8"
    )

    fm03_contract = {
        "model_id": "FM03",
        "slots": ["FM03-F0-FB", "FM03-F1-FB", "FM03-F2-FB"],
        "checkpoint_path": str(CKPT_PATH),
        "checkpoint_size_bytes": ckpt_size,
        "checkpoint_sha256": ckpt_sha,
        "hyperparameters": {
            "n_estimators": 16,
            "batch_size": 1,
            "offload_mode": "cpu",
            "use_amp": "auto",
            "use_fa3": False,
            "random_state": 42,
            "allow_auto_download": False,
        },
        "device_requirement": "cuda",
        "prospective_tolerance_um": 0.10,
        "probe_protocol": "Context A (released) vs Context B (kept alive through controller G08 readiness & 17-condition held-out inference) on predefined 64-row synthetic probe",
        "contexts": fm03_ctx_info,
    }
    (run_dir / "recovery_authorization" / "M08AFR_FM03_NUMERICAL_CONTRACT.json").write_text(
        json.dumps(fm03_contract, indent=2), encoding="utf-8"
    )

    probe_manifest = {
        "synthetic_probe": {
            "path": str(tier_s_probe),
            "sha256": tier_s_sha,
            "n_rows": 64,
            "source_run": PARENT_M08AF_ID,
        },
        "sg06_historical_probe": {
            "path": str(sg06_probe_csv),
            "sha256": sha256_file(sg06_probe_csv),
            "source_run": PARENT_M08A_ID,
        },
        "eval_matrices_count": len(eval_matrix_rows),
        "eval_matrices": eval_matrix_rows,
    }
    (run_dir / "recovery_authorization" / "M08AFR_PROBE_MANIFEST.json").write_text(
        json.dumps(probe_manifest, indent=2), encoding="utf-8"
    )

    feas_df = pd.DataFrame(
        [
            {
                "slot_id": s["slot_id"],
                "pipeline_id": s["pipeline_id"],
                "fold_id": s["fold_id"],
                "recovery_mode": s["recovery_mode"],
                "venv": s["venv"],
                "expected_predictions": s["expected_predictions"],
                "wall_clock_cap_s": s["wall_clock_cap_s"],
                "static_inputs_verified": True,
                "feasible": True,
            }
            for s in allowlist["allowed_slots"]
        ]
    )
    feas_df.to_csv(run_dir / "recovery_authorization" / "M08AFR_RECOVERY_FEASIBILITY_REGISTER.csv", index=False)

    frozen_manifest = {
        "run_id": run_id,
        "run_dir": str(run_dir),
        "created_at": dt.datetime.now().isoformat(),
        "allowlist_path": str(run_dir / "recovery_authorization" / "M08AFR_AUTHORIZATION_ALLOWLIST.json"),
        "sg06_contract_path": str(run_dir / "recovery_authorization" / "M08AFR_SG06_NUMERICAL_CONTRACT.json"),
        "fm03_contract_path": str(run_dir / "recovery_authorization" / "M08AFR_FM03_NUMERICAL_CONTRACT.json"),
        "probe_manifest_path": str(run_dir / "recovery_authorization" / "M08AFR_PROBE_MANIFEST.json"),
        "checkpoint_sha256": ckpt_sha,
        "sg06_artifact_sha256": sg06_contract["artifact_sha256"],
        "eval_matrices_verified": len(eval_matrix_rows),
        "total_authorized_new_predictions": 430848,
    }
    (run_dir / "recovery_authorization" / "M08AFR_FROZEN_RECOVERY_MANIFEST.json").write_text(
        json.dumps(frozen_manifest, indent=2), encoding="utf-8"
    )

    # Write a pointer file for downstream Run 27 scripts
    (REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    print(f"M08A-FR Preflight Complete: {run_id}")
    print(f"Run Dir: {run_dir}")
    print(f"Verified 51 label-free eval matrices; checkpoint SHA-256: {ckpt_sha}")


if __name__ == "__main__":
    main()
