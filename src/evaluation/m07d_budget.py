"""Durable SQLite transactional budget ledger with fail-closed no-retry enforcement (D-020D)."""

from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterator

import pandas as pd


class BudgetLedgerError(RuntimeError):
    """Raised on budget violation, duplicate slot, or corrupted ledger."""


class M07DBudgetLedger:
    def __init__(
        self,
        db_path: Path,
        *,
        max_attempts: int = 24,
        max_cumulative_sec: float = 21600.0,
        max_prediction_rows: int = 1661376,
    ) -> None:
        self.db_path = Path(db_path)
        self.max_attempts = max_attempts
        self.max_cumulative_sec = max_cumulative_sec
        self.max_prediction_rows = max_prediction_rows
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = None
        try:
            conn = sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
            conn.execute("PRAGMA integrity_check;").fetchone()
            yield conn
        except sqlite3.DatabaseError as exc:
            raise BudgetLedgerError(f"Corrupted or unreadable budget ledger: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    run_id TEXT NOT NULL,
                    variant_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    attempt_id TEXT NOT NULL,
                    reserved_utc TEXT NOT NULL,
                    terminal_state TEXT NOT NULL,
                    elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    prediction_rows INTEGER NOT NULL DEFAULT 0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    failure_reason TEXT,
                    UNIQUE(variant_id, fold_id)
                );
                """
            )
            conn.commit()

    def get_totals(self) -> Dict[str, Any]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0), COALESCE(SUM(accepted), 0) FROM attempts"
            ).fetchone()
            return {
                "consumed_attempts": int(row[0]),
                "used_cumulative_sec": float(row[1]),
                "total_prediction_rows": int(row[2]),
                "accepted_attempts": int(row[3]),
            }

    def reserve_slot(self, run_id: str, variant_id: str, fold_id: int, attempt_id: str = "attempt_001") -> None:
        if attempt_id != "attempt_001":
            raise BudgetLedgerError(f"Unauthorized retry attempt_id={attempt_id}; only attempt_001 allowed.")
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            existing = conn.execute(
                "SELECT terminal_state FROM attempts WHERE variant_id=? AND fold_id=?",
                (variant_id, int(fold_id)),
            ).fetchone()
            if existing is not None:
                raise BudgetLedgerError(
                    f"Duplicate/retry forbidden for ({variant_id}, fold={fold_id}); existing state={existing[0]}"
                )
            row = conn.execute(
                "SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0) FROM attempts"
            ).fetchone()
            consumed, used_sec, used_rows = int(row[0]), float(row[1]), int(row[2])
            if consumed >= self.max_attempts:
                raise BudgetLedgerError(f"Fitting count ceiling exceeded: {consumed} >= {self.max_attempts}")
            if used_sec >= self.max_cumulative_sec:
                raise BudgetLedgerError(f"Cumulative time ceiling exceeded: {used_sec:.2f} >= {self.max_cumulative_sec}")
            if used_rows >= self.max_prediction_rows:
                raise BudgetLedgerError(f"Prediction row ceiling exceeded: {used_rows} >= {self.max_prediction_rows}")

            conn.execute(
                """
                INSERT INTO attempts (run_id, variant_id, fold_id, attempt_id, reserved_utc, terminal_state)
                VALUES (?, ?, ?, ?, ?, 'RESERVED')
                """,
                (run_id, variant_id, int(fold_id), attempt_id, dt.datetime.now(dt.timezone.utc).isoformat()),
            )
            conn.commit()

    def finalize_slot(
        self,
        variant_id: str,
        fold_id: int,
        *,
        terminal_state: str,
        elapsed_sec: float,
        prediction_rows: int,
        accepted: bool,
        failure_reason: str = "",
    ) -> None:
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            cur = conn.execute(
                """
                UPDATE attempts
                SET terminal_state=?, elapsed_sec=?, prediction_rows=?, accepted=?, failure_reason=?
                WHERE variant_id=? AND fold_id=?
                """,
                (terminal_state, float(elapsed_sec), int(prediction_rows), 1 if accepted else 0, failure_reason, variant_id, int(fold_id)),
            )
            if cur.rowcount != 1:
                raise BudgetLedgerError(f"Cannot finalize unreserved slot ({variant_id}, fold={fold_id})")
            conn.commit()

    def export_csv(self, csv_path: Path) -> pd.DataFrame:
        with self._connect() as conn:
            df = pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(csv_path, index=False)
        return df
