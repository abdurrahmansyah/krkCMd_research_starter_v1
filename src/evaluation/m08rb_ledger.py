"""Durable fail-closed SQLite ledgers for Run 32 (M08R-B) synthetic and scientific budgets."""

from __future__ import annotations

from contextlib import closing
import datetime as dt
import json
from pathlib import Path
import sqlite3
from typing import Any

TERMINAL_STATES = {"FINALIZATION_VERIFIED", "FAILED", "BLOCKED"}
LEGAL_TRANSITIONS = {
    "REGISTERED": {"RESERVED", "BLOCKED", "FAILED"},
    "RESERVED": {"STARTED", "FAILED", "BLOCKED"},
    "STARTED": {"CLEAN_REPRODUCTION_COMPLETED", "FIT_COMPLETED", "FAILED", "BLOCKED"},
    "CLEAN_REPRODUCTION_COMPLETED": {"NUMERICAL_GATE_VERIFIED", "FAILED", "BLOCKED"},
    "FIT_COMPLETED": {"NUMERICAL_GATE_VERIFIED", "FAILED", "BLOCKED"},
    "NUMERICAL_GATE_VERIFIED": {"SCIENTIFIC_INFERENCE_AUTHORIZED", "FAILED", "BLOCKED"},
    "SCIENTIFIC_INFERENCE_AUTHORIZED": {"EVALUATION_COMPLETED", "FAILED", "BLOCKED"},
    "EVALUATION_COMPLETED": {"PRECOMMIT_VERIFIED", "FAILED", "BLOCKED"},
    "PRECOMMIT_VERIFIED": {"ACCEPTED_COMMITTED", "FAILED", "BLOCKED"},
    "ACCEPTED_COMMITTED": {"FINALIZATION_VERIFIED", "FAILED"},
}


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def init_ledger(db_path: Path, ledger_kind: str, run_id: str, auth_hash: str, roster_json: str, source_manifest_hash: str, max_attempts: int, max_cum_sec: float) -> None:
    if db_path.exists():
        raise FileExistsError(f"Ledger already exists: {db_path}")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute(
            """CREATE TABLE metadata (
                ledger_kind TEXT PRIMARY KEY,
                run_id TEXT NOT NULL,
                auth_hash TEXT NOT NULL,
                roster_json TEXT NOT NULL,
                source_manifest_hash TEXT NOT NULL,
                max_attempts INTEGER NOT NULL,
                max_cum_sec REAL NOT NULL,
                created_utc TEXT NOT NULL
            )"""
        )
        conn.execute(
            """CREATE TABLE attempts (
                attempt_id TEXT PRIMARY KEY,
                candidate_id TEXT NOT NULL,
                fold_id INTEGER,
                state TEXT NOT NULL,
                ceiling_sec REAL NOT NULL,
                elapsed_sec REAL,
                fits_executed INTEGER NOT NULL DEFAULT 0,
                evals_executed INTEGER NOT NULL DEFAULT 0,
                preds_generated INTEGER NOT NULL DEFAULT 0,
                preds_accepted INTEGER NOT NULL DEFAULT 0,
                disposition TEXT,
                publication_sha256 TEXT,
                error_msg TEXT,
                updated_utc TEXT NOT NULL
            )"""
        )
        conn.execute(
            """CREATE TABLE events (
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                attempt_id TEXT NOT NULL,
                from_state TEXT,
                to_state TEXT NOT NULL,
                detail TEXT,
                ts_utc TEXT NOT NULL
            )"""
        )
        conn.execute(
            "INSERT INTO metadata VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (ledger_kind, run_id, auth_hash, roster_json, source_manifest_hash, max_attempts, max_cum_sec, _utc_now()),
        )


def _connect(db_path: Path, expected_run_id: str | None = None) -> sqlite3.Connection:
    if not db_path.exists():
        raise FileNotFoundError(f"Missing initialized ledger: {db_path}")
    conn = sqlite3.connect(db_path)
    if expected_run_id is not None:
        row = conn.execute("SELECT run_id FROM metadata").fetchone()
        if not row or row[0] != expected_run_id:
            conn.close()
            raise ValueError(f"Mismatched run_id in ledger: {row}")
    return conn


def reserve_attempt(
    db_path: Path,
    run_id: str,
    attempt_id: str,
    candidate_id: str,
    fold_id: int | None,
    ceiling_sec: float,
    allowed_candidates: set[str],
    allowed_attempts: set[str],
    source_actual: dict[str, str],
    source_expected: dict[str, str],
) -> None:
    if candidate_id not in allowed_candidates:
        raise ValueError(f"Unauthorized candidate: {candidate_id!r}")
    if attempt_id not in allowed_attempts:
        raise ValueError(f"Unauthorized attempt: {attempt_id!r}")
    for k, exp in source_expected.items():
        if k not in source_actual:
            raise FileNotFoundError(f"Missing source dependency: {k}")
        if source_actual[k] != exp:
            raise ValueError(f"Source hash mismatch for {k}")

    with closing(_connect(db_path, run_id)) as conn, conn:
        meta = conn.execute("SELECT max_attempts, max_cum_sec FROM metadata").fetchone()
        max_attempts, max_cum_sec = int(meta[0]), float(meta[1])
        existing = conn.execute("SELECT state FROM attempts WHERE attempt_id=?", (attempt_id,)).fetchone()
        if existing is not None:
            raise RuntimeError(f"Duplicate or retry attempt rejected: {attempt_id!r} (state={existing[0]})")
        cnt = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
        if cnt >= max_attempts:
            raise RuntimeError(f"Attempt capacity exhausted ({cnt}/{max_attempts})")
        used_sec = conn.execute("SELECT COALESCE(SUM(COALESCE(elapsed_sec, ceiling_sec)), 0.0) FROM attempts").fetchone()[0]
        if used_sec + ceiling_sec > max_cum_sec + 1e-9:
            raise RuntimeError(f"Cumulative budget exhausted: {used_sec} + {ceiling_sec} > {max_cum_sec}")
        conn.execute(
            "INSERT INTO attempts (attempt_id, candidate_id, fold_id, state, ceiling_sec, updated_utc) VALUES (?, ?, ?, 'RESERVED', ?, ?)",
            (attempt_id, candidate_id, fold_id, ceiling_sec, _utc_now()),
        )
        conn.execute(
            "INSERT INTO events (attempt_id, from_state, to_state, detail, ts_utc) VALUES (?, NULL, 'RESERVED', ?, ?)",
            (attempt_id, f"ceiling={ceiling_sec}", _utc_now()),
        )


def transition_attempt(
    db_path: Path,
    run_id: str,
    attempt_id: str,
    to_state: str,
    detail: str = "",
    elapsed_sec: float | None = None,
    fits_executed: int | None = None,
    evals_executed: int | None = None,
    preds_generated: int | None = None,
    preds_accepted: int | None = None,
    disposition: str | None = None,
    publication_sha256: str | None = None,
    error_msg: str | None = None,
) -> None:
    with closing(_connect(db_path, run_id)) as conn, conn:
        row = conn.execute("SELECT state FROM attempts WHERE attempt_id=?", (attempt_id,)).fetchone()
        if row is None:
            raise KeyError(f"Unknown attempt: {attempt_id!r}")
        cur_state = row[0]
        if cur_state in TERMINAL_STATES:
            raise RuntimeError(f"Illegal terminal-state mutation: {cur_state} -> {to_state}")
        if to_state not in LEGAL_TRANSITIONS.get(cur_state, set()):
            raise RuntimeError(f"Illegal state transition: {cur_state} -> {to_state}")
        conn.execute(
            """UPDATE attempts SET state=?,
               elapsed_sec=COALESCE(?, elapsed_sec),
               fits_executed=COALESCE(?, fits_executed),
               evals_executed=COALESCE(?, evals_executed),
               preds_generated=COALESCE(?, preds_generated),
               preds_accepted=COALESCE(?, preds_accepted),
               disposition=COALESCE(?, disposition),
               publication_sha256=COALESCE(?, publication_sha256),
               error_msg=COALESCE(?, error_msg),
               updated_utc=? WHERE attempt_id=?""",
            (to_state, elapsed_sec, fits_executed, evals_executed, preds_generated, preds_accepted, disposition, publication_sha256, error_msg, _utc_now(), attempt_id),
        )
        conn.execute(
            "INSERT INTO events (attempt_id, from_state, to_state, detail, ts_utc) VALUES (?, ?, ?, ?, ?)",
            (attempt_id, cur_state, to_state, detail, _utc_now()),
        )
