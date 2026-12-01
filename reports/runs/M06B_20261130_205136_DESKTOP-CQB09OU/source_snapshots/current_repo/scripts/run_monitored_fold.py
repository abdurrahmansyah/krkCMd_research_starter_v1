"""
scripts/run_monitored_fold.py

Runs one monitored worker fold via scripts/resource_policy.py inside .venv (which has psutil).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from resource_policy import refresh_available_resources, run_monitored_subprocess  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--python-exec", required=True)
    parser.add_argument("--timeout-sec", type=int, required=True)
    parser.add_argument("--monitor-gpu", action="store_true")
    parser.add_argument("--runner-out", required=True)
    parser.add_argument("worker_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    wargs = list(args.worker_args)
    if wargs and wargs[0] == "--":
        wargs = wargs[1:]

    budget = refresh_available_resources(ROOT)
    cmd = [args.python_exec, "-m", "src.evaluation.m05_inner_cv_worker", *wargs]
    res = run_monitored_subprocess(
        cmd,
        timeout_sec=args.timeout_sec,
        cpu_threads=16,
        ram_budget_bytes=budget.ram_budget_bytes,
        vram_budget_bytes=budget.vram_budget_bytes,
        monitor_gpu=args.monitor_gpu,
        cwd=ROOT,
    )
    Path(args.runner_out).write_text(json.dumps(res, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
