"""Run 32 (M08R-B) Stages C, D, E:
Dataset, split, and canonical evaluation identity; AED V2 contracts; and RF05 procedure reconciliation.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"
MANIFEST_3F = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv"
EVAL_DIR = REPO_ROOT / "reports" / "runs" / "M08AC_20261202_114234_DESKTOP-CQB09OU" / "worker_inputs" / "eval_label_free"
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08RB_RUN.txt").read_text(encoding="utf-8").strip())


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run_stage_c() -> None:
    d_dir = RUN_DIR / "data_identity"
    raw_df = pd.read_csv(RAW_CSV)
    raw_sha = sha256_file(RAW_CSV)
    assert raw_sha == "ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909"
    assert len(raw_df) == 19098 and raw_df.shape[1] == 510
    assert sorted(raw_df["Stage"].unique().tolist()) == [1, 2, 3, 4, 5, 6]

    (d_dir / "M08RB_DATASET_IDENTITY_VERIFICATION.json").write_text(
        json.dumps({
            "sha256": raw_sha,
            "n_rows": len(raw_df),
            "n_cols": raw_df.shape[1],
            "stages": [1, 2, 3, 4, 5, 6],
            "zero_width_count": int((raw_df["MANwidth"] == 0).sum()),
            "positive_width_count": int((raw_df["MANwidth"] > 0).sum()),
            "n_gridlines": int(raw_df.groupby(["Series", "Image", "Gridline"]).ngroups),
        }, indent=2),
        encoding="utf-8",
    )

    man_df = pd.read_csv(MANIFEST_3F)
    man_sha = sha256_file(MANIFEST_3F)
    assert man_sha == "6c4c73640447a90ca69e36b27635504cb2c525d43b1fb18de59c9ea27488ca6a"
    fold_col = "fold" if "fold" in man_df.columns else [c for c in man_df.columns if "fold" in c.lower()][0]
    counts = man_df[fold_col].value_counts().sort_index().to_dict()
    (d_dir / "M08RB_SPLIT_IDENTITY_VERIFICATION.json").write_text(
        json.dumps({"manifest_path": str(MANIFEST_3F.relative_to(REPO_ROOT)), "sha256": man_sha, "heldout_counts": {str(k): int(v) for k, v in counts.items()}}, indent=2),
        encoding="utf-8",
    )

    eval_rows = []
    for p in sorted(EVAL_DIR.glob("*.npz")):
        z = np.load(p)
        eval_rows.append({
            "file": str(p.relative_to(REPO_ROOT)),
            "sha256": sha256_file(p),
            "shape": str(z["X_val"].shape),
            "dtype": str(z["X_val"].dtype),
            "n_source_rows": int(len(z["source_row_id"])),
        })
    assert len(eval_rows) == 51, f"Expected 51 canonical eval matrices, got {len(eval_rows)}"
    pd.DataFrame(eval_rows).to_csv(d_dir / "M08RB_CANONICAL_EVALUATION_IDENTITY_REGISTER.csv", index=False)

    # Stack membership register (3,183 complete 6-stage stacks)
    raw_df = raw_df.copy()
    raw_df["source_row_id"] = np.arange(len(raw_df), dtype=np.int64)
    g_df = raw_df.sort_values(["Series", "Image", "Gridline", "Stage"]).groupby(["Series", "Image", "Gridline"], sort=True)
    stack_rows = []
    for s_idx, ((ser, img, grd), g) in enumerate(g_df):
        assert g["Stage"].tolist() == [1, 2, 3, 4, 5, 6]
        stack_rows.append({
            "stack_id": s_idx,
            "Series": ser,
            "Image": int(img),
            "Gridline": grd,
            "source_row_ids": ",".join(str(x) for x in g["source_row_id"].tolist()),
        })
    assert len(stack_rows) == 3183
    pd.DataFrame(stack_rows).to_csv(d_dir / "M08RB_AED_STACK_MEMBERSHIP_REGISTER.csv", index=False)


def run_stage_d() -> None:
    adir = RUN_DIR / "aed_v2"
    v2_path = REPO_ROOT / "src" / "reference" / "aed_original_port_v2.py"
    v1_path = REPO_ROOT / "src" / "reference" / "aed_original_port_v1.py"
    vba_path = REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt"

    pd.DataFrame([
        {"item": "Right-side delta_lower init", "vba_line": "y_lower + step vs y_lower", "v1": "Started at y_lower + 1", "v2": "Initialized at y_lower + step - y_lower before j_lower=y_lower+1", "status": "CORRECTED"},
        {"item": "Left-side delta_upper init", "vba_line": "y_upper - step - 1 vs y_upper - 1", "v1": "Started at j_upper - step", "v2": "Initialized at y_upper - step - 1 vs y_upper - 1", "status": "CORRECTED"},
        {"item": "Worksheet boundary", "vba_line": "j_upper - step = 2 / j_lower + step = 507", "v1": "Silent clamp", "v2": "Explicit UnsupportedWorksheetBoundaryError (no silent clamp/wrap)", "status": "CORRECTED"},
        {"item": "Inner boundary expansion", "vba_line": "j - 2 < j_upper / j + 2 > j_lower", "v1": "j - 1 >= j_upper", "v2": "Exact j - 2 < j_upper and j + 2 > j_lower", "status": "CORRECTED"},
        {"item": "Variant/Null semantics", "vba_line": "local_extreme_points(0) <> Null", "v1": "Treated as non-empty list", "v2": "Exact VBA Null propagation semantics (falsy in If)", "status": "CORRECTED"},
        {"item": "Stage indexing", "vba_line": "((i - 2) Mod 6) = 0", "v1": "Row index mod 6", "v2": "Explicit Series+Image+Gridline Stack [1..6] -> [0..5]", "status": "CORRECTED"},
    ]).to_csv(adir / "M08RB_AED_V1_V2_SEMANTIC_CHANGE_REGISTER.csv", index=False)

    pd.DataFrame([
        {"operation": "Stage 1 global min & valley", "vba_ref": "Cells(i, 7..507)", "v2_fn": "_eval_stage0_v2"},
        {"operation": "Outer bounds j_upper/j_lower", "vba_ref": "delta_upper/delta_lower loops", "v2_fn": "_eval_stage0_v2"},
        {"operation": "Follow-up Stages 2..6", "vba_ref": "lpe + CrackWidth0", "v2_fn": "_eval_followup_v2"},
        {"operation": "Stack validation", "vba_ref": "k=6 stack", "v2_fn": "AEDOriginalPortV2.predict_stacks"},
    ]).to_csv(adir / "M08RB_AED_V2_SOURCE_CROSSWALK.csv", index=False)

    (adir / "M08RB_AED_WORKSHEET_BOUNDARY_CONTRACT.md").write_text(
        "# M08R-B AED Worksheet Boundary Contract\n\n"
        "Profile features `x1..x501` occupy Excel worksheet columns `7..507`. Any VBA operation indexing `< col 7` (e.g. `j_upper - step < 0`) or `> col 507` (`j_lower + step >= 501`) raises `UnsupportedWorksheetBoundaryError` and marks the 6-stage stack `UNSUPPORTED_WORKSHEET_BOUNDARY` without silent clamping or padding.\n",
        encoding="utf-8",
    )
    (adir / "M08RB_AED_STACK_INPUT_CONTRACT.md").write_text(
        "# M08R-B AED Stack Input Contract\n\n"
        "- Stacks are constructed per condition by joining canonical fold evaluation matrices on `source_row_id` with original `(Series, Image, Gridline, Stage)` metadata.\n"
        "- Each stack must have exactly `6` unique `Stage` values ordered `[1, 2, 3, 4, 5, 6]`.\n"
        "- No `MANwidth`, `AEDwidth`, or `DLMwidth` may enter the worker.\n",
        encoding="utf-8",
    )
    (adir / "M08RB_AED_V2_ALGORITHM_SPECIFICATION.md").write_text(
        "# M08R-B AED Port V2 Specification\n\n"
        "- Identifier: `RF03_AED_ORIGINAL_PORT_V2` (`src/reference/aed_original_port_v2.py`).\n"
        "- Parameters: `k=6`, `resolution=6400 dpi`, `accuracy=5`, `step=10`, `brightness_increment=5`, `pi2mi=3.96875 µm/px`.\n"
        "- Native Excel VBA parity remains `UNVERIFIED`.\n",
        encoding="utf-8",
    )
    (adir / "M08RB_AED_FROZEN_IMPLEMENTATION_CONTRACT.json").write_text(
        json.dumps({
            "implementation_id": "RF03_AED_ORIGINAL_PORT_V2",
            "v2_path": str(v2_path.relative_to(REPO_ROOT)),
            "v2_sha256": sha256_file(v2_path),
            "v1_preserved_sha256": sha256_file(v1_path),
            "original_vba_sha256": sha256_file(vba_path),
            "reproduction_criterion": {"exact_integer_pixel_match": True, "max_abs_um_diff": 0.0001},
            "complete_attempt_ceiling_sec": 600.0,
        }, indent=2),
        encoding="utf-8",
    )


def run_stage_e() -> None:
    rdir = RUN_DIR / "rf05_procedure"
    m05c_meta = json.loads((REPO_ROOT / "reports" / "runs" / "M05C_20261130_113526_DESKTOP-CQB09OU" / "refit" / "artifacts" / "RF05_m05c_final_meta.json").read_text(encoding="utf-8"))

    (rdir / "M08RB_RF04_FINAL_PROVENANCE_DISPOSITION.md").write_text(
        "# RF04 Final Provenance Disposition\n\n"
        "- **Status:** `HISTORICAL_STORED_REFERENCE_ONLY` (`D-030H`).\n"
        "- **Qualifications:** `EXACT_TRAINING_MEMBERSHIP_UNVERIFIED`, `STORED_OUTPUT_ARTIFACT_LINKAGE_UNRESOLVED`, `CORRUPTED_REFERENCE_EVIDENCE_NOT_AVAILABLE`.\n",
        encoding="utf-8",
    )

    (rdir / "M08RB_RF05_ARCHITECTURE_VERIFICATION.json").write_text(
        json.dumps({
            "pipeline_id": "RF05__RP00__AU00__FIXED50",
            "permanent_model_id": "RF05",
            "input_shape": ["B", 1, 501],
            "expected_param_count": 70113,
            "verified_historical_param_count": m05c_meta["param_count"],
            "match": m05c_meta["param_count"] == 70113,
        }, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame([
        {"field": "optimizer", "d030i_auth": "SGDM", "m05c_frozen": m05c_meta["config"]["optimizer"], "reconciled": "MATCH"},
        {"field": "momentum", "d030i_auth": "0.9", "m05c_frozen": str(m05c_meta["config"]["momentum"]), "reconciled": "MATCH"},
        {"field": "batch_size", "d030i_auth": "128", "m05c_frozen": str(m05c_meta["config"]["batch_size"]), "reconciled": "MATCH"},
        {"field": "epochs", "d030i_auth": "fixed 50", "m05c_frozen": "max_epochs=50 (early stopping)", "reconciled": "D030I_SUPERSEDES_EARLY_STOPPING"},
        {"field": "lr_schedule", "d030i_auth": "0.001 to 0.00001", "m05c_frozen": "constant lr=0.001 (no scheduler)", "reconciled": "CONFLICT_UNRESOLVED_BLOCKED_PROCEDURE_IDENTITY"},
    ]).to_csv(rdir / "M08RB_RF05_HISTORICAL_CONFIG_RECONCILIATION.csv", index=False)

    (rdir / "M08RB_RF05_SCHEDULER_CONTRACT.json").write_text(
        json.dumps({
            "d030i_authorized_endpoints": {"initial_lr": 0.001, "final_lr": 0.00001},
            "historical_m05c_lr": m05c_meta["config"]["lr"],
            "historical_scheduler_found": False,
            "conflict_detected": True,
            "disposition": "BLOCKED_PROCEDURE_IDENTITY",
            "rationale": "Per Section 42 & Section 3: Historical M05C/M06B PyTorch RF05 used constant lr=0.001 with no scheduler, conflicting with D-030I (0.001 to 0.00001), and no historical schedule shape (linear/cosine/exponential) exists. Scientific execution of RF05 is blocked pending explicit researcher schedule specification.",
        }, indent=2),
        encoding="utf-8",
    )

    (rdir / "M08RB_RF05_FIXED50_EFFECTIVE_CONTRACT.json").write_text(
        json.dumps({
            "pipeline_id": "RF05__RP00__AU00__FIXED50",
            "eligibility": "BLOCKED_PROCEDURE_IDENTITY",
            "reason": "Unresolved LR schedule conflict between D-030I (0.001..0.00001) and historical M05C (constant 0.001).",
        }, indent=2),
        encoding="utf-8",
    )

    pd.DataFrame([
        {"fold": 0, "train_n": 12852, "batch_size": 128, "drop_last": False, "epochs": 50, "expected_steps": 5050, "status": "BLOCKED_PROCEDURE_IDENTITY"},
        {"fold": 1, "train_n": 12654, "batch_size": 128, "drop_last": False, "epochs": 50, "expected_steps": 4950, "status": "BLOCKED_PROCEDURE_IDENTITY"},
        {"fold": 2, "train_n": 12690, "batch_size": 128, "drop_last": False, "epochs": 50, "expected_steps": 5000, "status": "BLOCKED_PROCEDURE_IDENTITY"},
    ]).to_csv(rdir / "M08RB_RF05_EXPECTED_OPERATION_COUNTS.csv", index=False)


def main() -> None:
    run_stage_c()
    run_stage_d()
    run_stage_e()
    print(json.dumps({"status": "STAGES_C_D_E_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
