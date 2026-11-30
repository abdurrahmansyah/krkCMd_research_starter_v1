"""
scripts/run_m06_prepare_data_and_corruptions.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.evaluation.m06_data_and_perturbations import (
    freeze_and_generate_corruptions,
    prepare_m06_authorized_data,
)


def main() -> None:
    run_dirs = sorted((REPO_ROOT / "reports" / "runs").glob("M06_*"))
    if not run_dirs:
        raise RuntimeError("No M06 run directory found.")
    run_dir = run_dirs[-1]
    prep = prepare_m06_authorized_data(run_dir)
    manifest = freeze_and_generate_corruptions(run_dir, prep)
    print(json.dumps({
        "run_dir": str(run_dir),
        "val_rows": int(prep["val_audit"]["validation_rows"]),
        "train_context_rows": int(prep["val_audit"]["train_context_rows"]),
        "conditions_generated": len(manifest),
    }, indent=2))


if __name__ == "__main__":
    main()
