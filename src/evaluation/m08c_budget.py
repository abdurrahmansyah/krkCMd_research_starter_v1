"""M08C Durable SQLite statistical execution ledger (m08c_statistical_budget.sqlite)."""

from __future__ import annotations

from contextlib import closing
import datetime as dt
from pathlib import Path
import sqlite3


def init_stat_ledger(db_path: Path, run_id: str, auth_hash: str, contract_hash: str, source_hash: str, max_draws: int = 20000, max_cum_sec: float = 1800.0) -> None:
    if db_path.exists():
        raise FileExistsError(f"Statistical ledger already exists: {db_path}")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute("CREATE TABLE metadata (run_id TEXT PRIMARY KEY, auth_hash TEXT, contract_hash TEXT, source_hash TEXT, max_draws INTEGER, max_cum_sec REAL, created_utc TEXT)")
        conn.execute("CREATE TABLE schemes (scheme_id TEXT PRIMARY KEY, state TEXT, n_draws INTEGER, elapsed_sec REAL, draw_sha256 TEXT, updated_utc TEXT)")
        conn.execute("INSERT INTO metadata VALUES (?, ?, ?, ?, ?, ?, ?)", (run_id, auth_hash, contract_hash, source_hash, max_draws, max_cum_sec, dt.datetime.now(dt.timezone.utc).isoformat()))


def record_scheme(db_path: Path, run_id: str, scheme_id: str, state: str, n_draws: int, elapsed_sec: float, draw_sha256: str) -> None:
    if not db_path.exists():
        raise FileNotFoundError(f"Missing statistical ledger: {db_path}")
    with closing(sqlite3.connect(db_path)) as conn, conn:
        meta = conn.execute("SELECT run_id, max_draws, max_cum_sec FROM metadata").fetchone()
        if meta[0] != run_id:
            raise ValueError("Mismatched run_id")
        if conn.execute("SELECT state FROM schemes WHERE scheme_id=?", (scheme_id,)).fetchone() is not None:
            raise RuntimeError(f"Duplicate scheme execution rejected: {scheme_id}")
        used_draws, used_sec = conn.execute("SELECT COALESCE(SUM(n_draws),0), COALESCE(SUM(elapsed_sec),0.0) FROM schemes").fetchone()
        if used_draws + n_draws > int(meta[1]):
            raise RuntimeError("Bootstrap draw budget exhausted")
        if used_sec + elapsed_sec > float(meta[2]):
            raise RuntimeError("Cumulative statistical time budget exhausted")
        conn.execute("INSERT INTO schemes VALUES (?, ?, ?, ?, ?, ?)", (scheme_id, state, n_draws, elapsed_sec, draw_sha256, dt.datetime.now(dt.timezone.utc).isoformat()))
