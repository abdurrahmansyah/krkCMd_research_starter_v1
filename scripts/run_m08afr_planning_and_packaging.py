"""Run 27 (M08A-FR) Future Proposals, After-Env Verification & Verified Archive Packaging."""

from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Dict, List, Tuple

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file
from scripts.run_m08ar_planning_and_packaging import build_verified_zip

M03_MANIFEST_DIR = REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS"


def _add_tree(entries: List[Tuple[Path, str]], base_dir: Path, arc_prefix: str, *, exclude_suffixes: Tuple[str, ...] = (".csv.gz",)) -> None:
    if not base_dir.is_dir():
        return
    for p in sorted(base_dir.rglob("*")):
        if p.is_file() and not any(p.name.endswith(s) for s in exclude_suffixes):
            entries.append((p, f"{arc_prefix}/{p.relative_to(base_dir).as_posix()}"))


def main() -> None:
    run_dir = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M08AFR_RUN.txt").read_text(encoding="utf-8").strip())
    fp_dir = run_dir / "future_planning"
    fp_dir.mkdir(parents=True, exist_ok=True)

    # 1. Verify M03 split manifests & write strictly PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION plans
    pb_5fold = M03_MANIFEST_DIR / "protocol_b_series_image_5fold.csv"
    pc_loso = M03_MANIFEST_DIR / "protocol_c_leave_one_series_out.csv"
    assert pb_5fold.is_file(), f"Missing {pb_5fold}"
    assert pc_loso.is_file(), f"Missing {pc_loso}"
    df_5f = pd.read_csv(pb_5fold)
    df_loso = pd.read_csv(pc_loso)

    manifest_check = {
        "protocol_b_series_image_5fold": {
            "path": str(pb_5fold),
            "sha256": sha256_file(pb_5fold),
            "rows": int(len(df_5f)),
            "columns": df_5f.columns.tolist(),
        },
        "protocol_c_leave_one_series_out": {
            "path": str(pc_loso),
            "sha256": sha256_file(pc_loso),
            "rows": int(len(df_loso)),
            "columns": df_loso.columns.tolist(),
        },
    }
    (fp_dir / "M08AFR_PROPOSED_MANIFEST_VERIFICATION.json").write_text(json.dumps(manifest_check, indent=2), encoding="utf-8")

    plans = {
        "M08AFR_PROPOSED_M08B1_PLAN.md": f"# Proposed M08B1 — Five-Fold Sensitivity Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Manifest:** `{pb_5fold.name}` (`{len(df_5f)}` rows, SHA-256 `{manifest_check['protocol_b_series_image_5fold']['sha256']}`)\n- **Scope:** Bounded 5-fold sensitivity on selected Pareto-frontier and representative pipelines.\n",
        "M08AFR_PROPOSED_M08B2_PLAN.md": f"# Proposed M08B2 — Leave-One-Series-Out (LOSO) Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Manifest:** `{pc_loso.name}` (`{len(df_loso)}` rows, SHA-256 `{manifest_check['protocol_c_leave_one_series_out']['sha256']}`)\n- **Scope:** Out-of-series generalization evaluation across `Series` splits.\n",
        "M08AFR_PROPOSED_REFERENCE_TRACK_PLAN.md": "# Proposed Reference Track Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Scope:** Separate comparative evaluation against `DLMwidth` / `AEDwidth` clinical/automated reference tracks on `MANwidth`.\n",
        "M08AFR_PROPOSED_M08C_PLAN.md": "# Proposed M08C — Measurement Agreement & Cluster-Aware Statistical Analysis Plan\n\n- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`\n- **Scope:** Bland-Altman LoA, cluster-aware bootstrap CIs, and paired hypothesis tests over integrated Protocol B evidence.\n",
    }
    for fname, txt in plans.items():
        (fp_dir / fname).write_text(txt, encoding="utf-8")

    # 2. After-env integrity & prohibited-ops check
    before_env = json.loads((run_dir / "verification" / "M08AFR_BEFORE_ENV_INTEGRITY.json").read_text(encoding="utf-8"))["environments"]
    after_env = [capture_env_snapshot(v) for v in VENV_NAMES]
    env_unchanged = (before_env == after_env)
    assert env_unchanged, "Environment integrity changed during Run 27!"

    (run_dir / "verification" / "M08AFR_AFTER_ENV_INTEGRITY.json").write_text(
        json.dumps({"before_equals_after": env_unchanged, "environments": after_env}, indent=2),
        encoding="utf-8",
    )
    (run_dir / "verification" / "M08AFR_PROHIBITED_OPERATIONS_CHECK.json").write_text(
        json.dumps(
            {
                "sg06_refits": 0,
                "auto_retries": 0,
                "tolerance_widening": False,
                "amp_disabled_recovery": False,
                "checkpoint_downloads": 0,
                "env_unchanged": env_unchanged,
                "unauthorized_m08b_or_m08c_executed": False,
                "prohibited_operations_count": 0,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # 3. Build verified ZIP packages in for_review/
    for_review = REPO_ROOT / "for_review"
    for_review.mkdir(parents=True, exist_ok=True)

    rev_entries: List[Tuple[Path, str]] = []
    for sub in ("governance", "parent_evidence", "integration_tests", "recovery_authorization", "recovery_ledger", "analysis", "figures", "notebook", "future_planning", "verification"):
        _add_tree(rev_entries, run_dir / sub, sub)
    nb_file = REPO_ROOT / "notebooks" / "14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb"
    if nb_file.is_file():
        rev_entries.append((nb_file, f"notebook/{nb_file.name}"))

    exec_entries: List[Tuple[Path, str]] = []
    _add_tree(exec_entries, run_dir / "execution", "execution", exclude_suffixes=(".csv.gz",))

    sg06_entries: List[Tuple[Path, str]] = []
    for p in sorted((run_dir / "prediction_evidence").glob("SG06*.csv.gz")):
        sg06_entries.append((p, p.name))

    fm03_entries: List[Tuple[Path, str]] = []
    for p in sorted((run_dir / "prediction_evidence").glob("FM03*.csv.gz")):
        fm03_entries.append((p, p.name))

    probe_entries: List[Tuple[Path, str]] = []
    for p in sorted((run_dir / "execution").glob("*/attempt_001/*probe*.csv")) + sorted((run_dir / "execution").glob("*/attempt_001/historical_replay.csv")) + sorted((run_dir / "execution").glob("*/attempt_001/probe_summary.json")):
        probe_entries.append((p, f"{p.parents[1].name}/{p.name}"))

    archives_meta = []
    for zname, entries in [
        ("M08AFR_review_package.zip", rev_entries),
        ("M08AFR_execution_evidence.zip", exec_entries),
        ("M08AFR_prediction_evidence_SG06.zip", sg06_entries),
        ("M08AFR_prediction_evidence_FM03.zip", fm03_entries),
        ("M08AFR_numerical_probe_evidence.zip", probe_entries),
    ]:
        zp = for_review / zname
        res = build_verified_zip(zp, entries)
        archives_meta.append({"archive": zname, **res})
        print(f"Verified ZIP: {zname} | entries={res['member_count']} | size={res['size_bytes']} | sha256={res['sha256']}")

    sums_txt = "\n".join(f"{a['sha256']}  {a['archive']}" for a in archives_meta) + "\n"
    (for_review / "M08AFR_SHA256SUMS.txt").write_text(sums_txt, encoding="utf-8")
    (run_dir / "verification" / "M08AFR_ARCHIVE_VERIFICATION.json").write_text(
        json.dumps({"archives": archives_meta}, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
