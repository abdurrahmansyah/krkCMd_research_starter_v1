"""Durable SQLite transactional budget ledger with strict lifecycle & monotonic deadlines for M08A (D-021F, D-021G)."""

from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, Iterator, Optional

import pandas as pd


class BudgetLedgerError(RuntimeError):
    """Raised on budget violation, invalid lifecycle transition, duplicate slot, or corrupted ledger."""


VALID_TRANSITIONS = {
    "RESERVED": {"TRAINING", "FAILED"},
    "TRAINING": {"TRAINED", "FAILED"},
    "TRAINED": {"EVALUATING", "FAILED"},
    "EVALUATING": {"ACCEPTED", "FAILED"},
    "ACCEPTED": set(),
    "FAILED": set(),
}

TERMINAL_STATES = {"ACCEPTED", "FAILED"}


class M08ABudgetLedger:
    def __init__(
        self,
        db_path: Path,
        *,
        max_attempts: int = 66,
        max_cumulative_sec: float = 57600.0,
        max_prediction_rows: int = 7142652,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.max_attempts = int(max_attempts)
        self.max_cumulative_sec = float(max_cumulative_sec)
        self.max_prediction_rows = int(max_prediction_rows)
        if require_existing and not self.db_path.exists():
            raise BudgetLedgerError(f"Required existing budget ledger missing: {self.db_path}")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = None
        try:
            conn = sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
            res = conn.execute("PRAGMA integrity_check;").fetchone()
            if not res or res[0] != "ok":
                raise BudgetLedgerError(f"Ledger integrity_check failed: {res}")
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
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    attempt_id TEXT NOT NULL,
                    reserved_utc TEXT NOT NULL,
                    updated_utc TEXT NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    started_monotonic REAL NOT NULL,
                    elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    prediction_rows INTEGER NOT NULL DEFAULT 0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    failure_reason TEXT,
                    UNIQUE(pipeline_id, fold_id)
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

    def get_slot(self, pipeline_id: str, fold_id: int) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT run_id, pipeline_id, fold_id, attempt_id, state, attempt_budget_sec,
                       started_monotonic, elapsed_sec, prediction_rows, accepted, failure_reason
                FROM attempts WHERE pipeline_id=? AND fold_id=?
                """,
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if row is None:
                return None
            return {
                "run_id": row[0],
                "pipeline_id": row[1],
                "fold_id": int(row[2]),
                "attempt_id": row[3],
                "state": row[4],
                "attempt_budget_sec": float(row[5]),
                "started_monotonic": float(row[6]),
                "elapsed_sec": float(row[7]),
                "prediction_rows": int(row[8]),
                "accepted": int(row[9]),
                "failure_reason": row[10],
            }

    def reserve_slot(
        self,
        run_id: str,
        pipeline_id: str,
        fold_id: int,
        *,
        attempt_id: str = "attempt_001",
        attempt_budget_sec: float = 1800.0,
        now_monotonic: Optional[float] = None,
    ) -> float:
        if attempt_id != "attempt_001":
            raise BudgetLedgerError(f"Unauthorized retry attempt_id={attempt_id}; only attempt_001 allowed.")
        t_mono = float(time.monotonic() if now_monotonic is None else now_monotonic)
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            existing = conn.execute(
                "SELECT state FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if existing is not None:
                raise BudgetLedgerError(
                    f"Slot ({pipeline_id}, fold={fold_id}) already consumed with state={existing[0]}; retries forbidden."
                )
            row = conn.execute(
                "SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0) FROM attempts"
            ).fetchone()
            consumed, used_sec, used_rows = int(row[0]), float(row[1]), int(row[2])
            if consumed + 1 > self.max_attempts:
                raise BudgetLedgerError(f"Attempt budget exceeded: {consumed + 1} > {self.max_attempts}")
            if used_sec >= self.max_cumulative_sec:
                raise BudgetLedgerError(f"Cumulative time budget exhausted: {used_sec:.2f}s >= {self.max_cumulative_sec:.2f}s")
            if used_rows >= self.max_prediction_rows:
                raise BudgetLedgerError(f"Prediction row budget exhausted: {used_rows} >= {self.max_prediction_rows}")

            conn.execute(
                """
                INSERT INTO attempts (
                    run_id, pipeline_id, fold_id, attempt_id, reserved_utc, updated_utc,
                    state, attempt_budget_sec, started_monotonic
                )
                VALUES (?, ?, ?, ?, ?, ?, 'RESERVED', ?, ?)
                """,
                (run_id, pipeline_id, int(fold_id), attempt_id, now_utc, now_utc, float(attempt_budget_sec), t_mono),
            )
            conn.commit()
        return t_mono

    def remaining_deadline_sec(
        self,
        pipeline_id: str,
        fold_id: int,
        *,
        now_monotonic: Optional[float] = None,
    ) -> float:
        slot = self.get_slot(pipeline_id, fold_id)
        if slot is None:
            raise BudgetLedgerError(f"Missing slot ({pipeline_id}, fold={fold_id})")
        if slot["state"] in TERMINAL_STATES:
            raise BudgetLedgerError(f"Slot ({pipeline_id}, fold={fold_id}) already terminal: {slot['state']}")
        t_mono = float(time.monotonic() if now_monotonic is None else now_monotonic)
        elapsed = max(0.0, t_mono - slot["started_monotonic"])
        totals = self.get_totals()
        cum_rem = max(0.0, self.max_cumulative_sec - totals["used_cumulative_sec"])
        att_rem = max(0.0, slot["attempt_budget_sec"] - elapsed)
        return min(att_rem, cum_rem)

    def transition_state(
        self,
        pipeline_id: str,
        fold_id: int,
        new_state: str,
        *,
        elapsed_sec: Optional[float] = None,
        prediction_rows: Optional[int] = None,
        failure_reason: Optional[str] = None,
    ) -> None:
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute(
                "SELECT state, elapsed_sec, prediction_rows FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if row is None:
                raise BudgetLedgerError(f"Cannot transition non-existent slot ({pipeline_id}, fold={fold_id})")
            cur_state = row[0]
            if cur_state in TERMINAL_STATES:
                raise BudgetLedgerError(
                    f"Terminal state immutability violated for ({pipeline_id}, fold={fold_id}): {cur_state} -> {new_state}"
                )
            if new_state not in VALID_TRANSITIONS.get(cur_state, set()):
                raise BudgetLedgerError(
                    f"Invalid lifecycle transition for ({pipeline_id}, fold={fold_id}): {cur_state} -> {new_state}"
                )

            new_elapsed = float(row[1]) if elapsed_sec is None else float(elapsed_sec)
            new_rows = int(row[2]) if prediction_rows is None else int(prediction_rows)
            accepted = 1 if new_state == "ACCEPTED" else 0

            if new_state == "ACCEPTED":
                other_row = conn.execute(
                    "SELECT COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0) FROM attempts WHERE NOT (pipeline_id=? AND fold_id=?)",
                    (pipeline_id, int(fold_id)),
                ).fetchone()
                other_sec, other_rows = float(other_row[0]), int(other_row[1])
                if other_sec + new_elapsed > self.max_cumulative_sec:
                    raise BudgetLedgerError(
                        f"Cumulative time cap exceeded on ACCEPTED: {other_sec + new_elapsed:.2f}s > {self.max_cumulative_sec:.2f}s"
                    )
                if other_rows + new_rows > self.max_prediction_rows:
                    raise BudgetLedgerError(
                        f"Prediction row cap exceeded on ACCEPTED: {other_rows + new_rows} > {self.max_prediction_rows}"
                    )

            conn.execute(
                """
                UPDATE attempts
                SET state=?, updated_utc=?, elapsed_sec=?, prediction_rows=?, accepted=?, failure_reason=?
                WHERE pipeline_id=? AND fold_id=?
                """,
                (new_state, now_utc, new_elapsed, new_rows, accepted, failure_reason, pipeline_id, int(fold_id)),
            )
            conn.commit()

    def export_dataframe(self) -> pd.DataFrame:
        with self._connect() as conn:
            return pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)
