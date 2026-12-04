"""Durable SQLite synthetic readiness ledger and fail-closed controller helpers for M08R-A."""

from __future__ import annotations

from contextlib import closing
import datetime as dt
import hashlib
import json
from pathlib import Path
import sqlite3
from typing import Any

ALLOWED_CANDIDATES = {"RF03", "RF04", "RF05"}
ALLOWED_JOBS = {"RR01", "RR02", "RR03", "RR04", "RR05"}
MAX_JOBS = 6
MAX_JOB_SEC = 600.0
MAX_CUM_SEC = 1800.0


def init_synthetic_ledger(db_path: Path, run_id: str, d029_auth: str, allowlist: dict[str, Any], source_manifest_hash: str) -> None:
    if db_path.exists():
        raise FileExistsError(f"Synthetic ledger already exists: {db_path}")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute(
            """CREATE TABLE metadata (
                run_id TEXT PRIMARY KEY,
                d029_authorization TEXT NOT NULL,
                allowlist_json TEXT NOT NULL,
                source_manifest_hash TEXT NOT NULL,
                max_jobs INTEGER NOT NULL,
                max_job_sec REAL NOT NULL,
                max_cum_sec REAL NOT NULL,
                created_utc TEXT NOT NULL
            )"""
        )
        conn.execute(
            """CREATE TABLE jobs (
                job_id TEXT PRIMARY KEY,
                candidate_id TEXT NOT NULL,
                state TEXT NOT NULL,
                ceiling_sec REAL NOT NULL,
                elapsed_sec REAL,
                ops_count INTEGER NOT NULL DEFAULT 0,
                disposition TEXT,
                error_msg TEXT,
                updated_utc TEXT NOT NULL
            )"""
        )
        conn.execute(
            "INSERT INTO metadata VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (run_id, d029_auth, json.dumps(allowlist), source_manifest_hash, MAX_JOBS, MAX_JOB_SEC, MAX_CUM_SEC, dt.datetime.now(dt.timezone.utc).isoformat()),
        )


def _open_existing_ledger(db_path: Path) -> sqlite3.Connection:
    if not db_path.exists():
        raise FileNotFoundError(f"Missing initialized ledger: {db_path}")
    return sqlite3.connect(db_path)


def validate_synthetic_input_not_actual(data_source_label: str, n_rows: int) -> None:
    bad_tokens = ["krkcmd_table", "manwidth", "aedwidth", "dlmwidth", "actual_data"]
    low = data_source_label.lower()
    if any(tok in low for tok in bad_tokens) or n_rows == 19098:
        raise PermissionError(f"Unauthorized actual-data input rejected: {data_source_label!r} (n_rows={n_rows})")


def reserve_job(db_path: Path, job_id: str, candidate_id: str, ceiling_sec: float, source_hashes: dict[str, str], expected_hashes: dict[str, str]) -> None:
    if candidate_id not in ALLOWED_CANDIDATES:
        raise ValueError(f"Invalid reference candidate: {candidate_id!r}")
    if job_id not in ALLOWED_JOBS:
        raise ValueError(f"Invalid synthetic job identity: {job_id!r}")
    if ceiling_sec <= 0 or ceiling_sec > MAX_JOB_SEC:
        raise ValueError(f"Ceiling {ceiling_sec} exceeds per-job cap {MAX_JOB_SEC}s")
    for k, exp in expected_hashes.items():
        if k not in source_hashes:
            raise FileNotFoundError(f"Missing required source: {k}")
        if source_hashes[k] != exp:
            raise ValueError(f"Source-hash mismatch for {k}: {source_hashes[k]} != {exp}")

    with closing(_open_existing_ledger(db_path)) as conn, conn:
        row = conn.execute("SELECT state FROM jobs WHERE job_id=?", (job_id,)).fetchone()
        if row is not None:
            if row[0] in ("FAILED", "BLOCKED", "FINALIZED"):
                raise RuntimeError(f"Unauthorized retry or duplicate job {job_id!r} (state={row[0]})")
            raise RuntimeError(f"Duplicate job {job_id!r} (state={row[0]})")
        cnt = conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        if cnt >= MAX_JOBS:
            raise RuntimeError(f"Max synthetic jobs ({MAX_JOBS}) exhausted.")
        cum = conn.execute("SELECT COALESCE(SUM(elapsed_sec), 0.0) FROM jobs").fetchone()[0]
        if cum + ceiling_sec > MAX_CUM_SEC + 1e-9:
            raise RuntimeError(f"Cumulative budget exhaustion: {cum} + {ceiling_sec} > {MAX_CUM_SEC}")
        conn.execute(
            "INSERT INTO jobs (job_id, candidate_id, state, ceiling_sec, elapsed_sec, ops_count, disposition, error_msg, updated_utc) VALUES (?, ?, 'RESERVED', ?, NULL, 0, NULL, NULL, ?)",
            (job_id, candidate_id, ceiling_sec, dt.datetime.now(dt.timezone.utc).isoformat()),
        )


def finalize_job(db_path: Path, job_id: str, state: str, elapsed_sec: float, ops_count: int, disposition: str, error_msg: str | None = None) -> None:
    if state not in ("FINALIZED", "BLOCKED", "FAILED"):
        raise ValueError(f"Invalid terminal state: {state!r}")
    with closing(_open_existing_ledger(db_path)) as conn, conn:
        conn.execute(
            "UPDATE jobs SET state=?, elapsed_sec=?, ops_count=?, disposition=?, error_msg=?, updated_utc=? WHERE job_id=?",
            (state, float(elapsed_sec), int(ops_count), disposition, error_msg, dt.datetime.now(dt.timezone.utc).isoformat(), job_id),
        )
