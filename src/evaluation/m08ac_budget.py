"""Durable SQLite ledger with capacity reservations, append-only lifecycle events, exclusive attempt dirs & transactional G16 for M08A-C."""

from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, Iterator, Optional

import pandas as pd


class BudgetLedgerError(RuntimeError):
    """Raised on budget, lifecycle, reservation, exclusivity, or ledger integrity failure."""


SCHEMA_VERSION = "m08ac_v1"

VALID_TRANSITIONS = {
    "AUTHORIZED": {"RESERVED", "BLOCKED", "FAILED"},
    "RESERVED": {"TRAINING", "FAILED", "BLOCKED", "INTERRUPTED"},
    "TRAINING": {"TRAINED", "FAILED", "INTERRUPTED"},
    "TRAINED": {"EVALUATING", "FAILED", "INTERRUPTED"},
    "EVALUATING": {"SCORED", "FAILED", "INTERRUPTED"},
    "SCORED": {"PREACCEPTANCE_VERIFIED", "FAILED", "INTERRUPTED"},
    "PREACCEPTANCE_VERIFIED": {"ACCEPTED", "FAILED", "INTERRUPTED"},
    "ACCEPTED": set(),
    "FAILED": set(),
    "BLOCKED": set(),
    "INTERRUPTED": set(),
}

TERMINAL_STATES = {"ACCEPTED", "FAILED", "BLOCKED", "INTERRUPTED"}


class M08ACBudgetLedger:
    def __init__(
        self,
        db_path: Path,
        *,
        run_id: Optional[str] = None,
        allowlist_sha256: Optional[str] = None,
        manifest_sha256: Optional[str] = None,
        max_attempts: int = 15,
        max_artifacts: int = 15,
        max_evals: int = 255,
        max_prediction_rows: int = 1623330,
        attempt_cap_sec: float = 1800.0,
        cumulative_cap_sec: float = 10800.0,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.max_attempts = int(max_attempts)
        self.max_artifacts = int(max_artifacts)
        self.max_evals = int(max_evals)
        self.max_prediction_rows = int(max_prediction_rows)
        self.attempt_cap_sec = float(attempt_cap_sec)
        self.cumulative_cap_sec = float(cumulative_cap_sec)

        if require_existing and not self.db_path.exists():
            raise BudgetLedgerError(f"Required existing ledger missing: {self.db_path}")

        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        is_new = not self.db_path.exists()
        self._init_db()
        if is_new:
            if not run_id or not allowlist_sha256 or not manifest_sha256:
                raise BudgetLedgerError("New ledger requires run_id, allowlist_sha256, and manifest_sha256")
            self._bind_run_metadata(run_id, allowlist_sha256, manifest_sha256)
        elif run_id or allowlist_sha256 or manifest_sha256:
            self._verify_run_metadata(run_id, allowlist_sha256, manifest_sha256)

    @contextmanager
    def _connect(self, *, readonly: bool = False) -> Iterator[sqlite3.Connection]:
        conn = None
        try:
            if readonly:
                uri = f"file:{self.db_path.as_posix()}?mode=ro"
                conn = sqlite3.connect(uri, uri=True, timeout=30.0)
            else:
                conn = sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
            res = conn.execute("PRAGMA integrity_check;").fetchone()
            if not res or res[0] != "ok":
                raise BudgetLedgerError(f"SQLite integrity_check failed: {res}")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise BudgetLedgerError(f"Corrupted or unreadable ledger: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS run_metadata (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    schema_version TEXT NOT NULL,
                    run_id TEXT NOT NULL,
                    allowlist_sha256 TEXT NOT NULL,
                    manifest_sha256 TEXT NOT NULL,
                    max_attempts INTEGER NOT NULL,
                    max_artifacts INTEGER NOT NULL,
                    max_evals INTEGER NOT NULL,
                    max_prediction_rows INTEGER NOT NULL,
                    attempt_cap_sec REAL NOT NULL,
                    cumulative_cap_sec REAL NOT NULL,
                    created_utc TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    run_id TEXT NOT NULL,
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    attempt_id TEXT NOT NULL,
                    attempt_dir TEXT NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    started_monotonic REAL NOT NULL,
                    elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    prediction_rows INTEGER NOT NULL DEFAULT 0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    artifact_sha256 TEXT,
                    scored_predictions_sha256 TEXT,
                    gate_report_sha256 TEXT,
                    failure_reason TEXT,
                    UNIQUE(pipeline_id, fold_id),
                    UNIQUE(attempt_dir)
                );
                CREATE TABLE IF NOT EXISTS capacity_reservations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    reserved_slots INTEGER NOT NULL,
                    reserved_artifacts INTEGER NOT NULL,
                    reserved_evals INTEGER NOT NULL,
                    reserved_rows INTEGER NOT NULL,
                    reserved_sec REAL NOT NULL,
                    active INTEGER NOT NULL DEFAULT 1,
                    UNIQUE(pipeline_id, fold_id)
                );
                CREATE TABLE IF NOT EXISTS lifecycle_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    attempt_id TEXT NOT NULL,
                    prev_state TEXT,
                    new_state TEXT NOT NULL,
                    event_utc TEXT NOT NULL,
                    detail TEXT
                );
                """
            )
            conn.commit()

    def _bind_run_metadata(self, run_id: str, allowlist_sha256: str, manifest_sha256: str) -> None:
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO run_metadata (
                    id, schema_version, run_id, allowlist_sha256, manifest_sha256,
                    max_attempts, max_artifacts, max_evals, max_prediction_rows,
                    attempt_cap_sec, cumulative_cap_sec, created_utc
                ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    SCHEMA_VERSION, run_id, allowlist_sha256, manifest_sha256,
                    self.max_attempts, self.max_artifacts, self.max_evals,
                    self.max_prediction_rows, self.attempt_cap_sec, self.cumulative_cap_sec, now_utc,
                ),
            )
            conn.commit()

    def _verify_run_metadata(self, run_id: Optional[str], allowlist_sha256: Optional[str], manifest_sha256: Optional[str]) -> None:
        with self._connect(readonly=True) as conn:
            row = conn.execute("SELECT run_id, allowlist_sha256, manifest_sha256 FROM run_metadata WHERE id=1").fetchone()
            if row is None:
                raise BudgetLedgerError("Existing ledger missing run_metadata")
            if run_id and row[0] != run_id:
                raise BudgetLedgerError(f"Run ID mismatch: {run_id} != {row[0]}")
            if allowlist_sha256 and row[1] != allowlist_sha256:
                raise BudgetLedgerError(f"Allowlist SHA mismatch: {allowlist_sha256} != {row[1]}")
            if manifest_sha256 and row[2] != manifest_sha256:
                raise BudgetLedgerError(f"Manifest SHA mismatch: {manifest_sha256} != {row[2]}")

    def assert_no_unresolved_attempts(self) -> None:
        with self._connect(readonly=True) as conn:
            rows = conn.execute(
                "SELECT pipeline_id, fold_id, state FROM attempts WHERE state NOT IN ('ACCEPTED', 'FAILED', 'BLOCKED', 'INTERRUPTED')"
            ).fetchall()
            if rows:
                raise BudgetLedgerError(f"Unresolved non-terminal attempt(s) block execution: {rows}")

    def get_totals(self) -> Dict[str, Any]:
        with self._connect(readonly=True) as conn:
            row = conn.execute(
                "SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0), COALESCE(SUM(accepted), 0) FROM attempts"
            ).fetchone()
            res_row = conn.execute(
                "SELECT COALESCE(SUM(reserved_sec), 0.0), COALESCE(SUM(reserved_rows), 0) FROM capacity_reservations WHERE active=1"
            ).fetchone()
            return {
                "consumed_attempts": int(row[0]),
                "used_cumulative_sec": float(row[1]),
                "accepted_prediction_rows": int(row[2]),
                "accepted_attempts": int(row[3]),
                "active_reserved_sec": float(res_row[0]),
                "active_reserved_rows": int(res_row[1]),
            }

    def get_slot(self, pipeline_id: str, fold_id: int) -> Optional[Dict[str, Any]]:
        with self._connect(readonly=True) as conn:
            row = conn.execute(
                """
                SELECT run_id, pipeline_id, fold_id, attempt_id, attempt_dir, state,
                       attempt_budget_sec, started_monotonic, elapsed_sec, prediction_rows,
                       accepted, artifact_sha256, scored_predictions_sha256, gate_report_sha256, failure_reason
                FROM attempts WHERE pipeline_id=? AND fold_id=?
                """,
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if row is None:
                return None
            return {
                "run_id": row[0], "pipeline_id": row[1], "fold_id": int(row[2]),
                "attempt_id": row[3], "attempt_dir": row[4], "state": row[5],
                "attempt_budget_sec": float(row[6]), "started_monotonic": float(row[7]),
                "elapsed_sec": float(row[8]), "prediction_rows": int(row[9]),
                "accepted": int(row[10]), "artifact_sha256": row[11],
                "scored_predictions_sha256": row[12], "gate_report_sha256": row[13],
                "failure_reason": row[14],
            }

    def reserve_slot(
        self,
        run_id: str,
        pipeline_id: str,
        fold_id: int,
        *,
        attempt_dir: Path,
        expected_rows: int,
        attempt_id: str = "attempt_001",
        now_monotonic: Optional[float] = None,
    ) -> float:
        self.assert_no_unresolved_attempts()
        if attempt_id != "attempt_001":
            raise BudgetLedgerError(f"Unauthorized retry attempt_id={attempt_id}; only attempt_001 allowed.")
        if attempt_dir.exists():
            raise BudgetLedgerError(f"Exclusive attempt directory already exists: {attempt_dir}")

        t_mono = float(time.monotonic() if now_monotonic is None else now_monotonic)
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            existing = conn.execute(
                "SELECT state FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if existing is not None:
                raise BudgetLedgerError(f"Slot ({pipeline_id}, fold={fold_id}) already exists with state={existing[0]}")

            tot = conn.execute(
                "SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0) FROM attempts"
            ).fetchone()
            act_res = conn.execute(
                "SELECT COALESCE(SUM(reserved_sec), 0.0), COALESCE(SUM(reserved_rows), 0), COALESCE(SUM(reserved_evals), 0) FROM capacity_reservations WHERE active=1"
            ).fetchone()
            consumed_slots = int(tot[0])
            used_sec = float(tot[1]) + float(act_res[0])
            used_rows = int(tot[2]) + int(act_res[1])
            used_evals = consumed_slots * 17

            if consumed_slots + 1 > self.max_attempts:
                raise BudgetLedgerError(f"Attempt cap exceeded: {consumed_slots + 1} > {self.max_attempts}")
            if used_evals + 17 > self.max_evals:
                raise BudgetLedgerError(f"Eval cap exceeded: {used_evals + 17} > {self.max_evals}")
            if used_rows + int(expected_rows) > self.max_prediction_rows:
                raise BudgetLedgerError(f"Prediction row cap exceeded: {used_rows + expected_rows} > {self.max_prediction_rows}")
            rem_cum = self.cumulative_cap_sec - used_sec
            if rem_cum <= 1.0:
                raise BudgetLedgerError(f"Cumulative time exhausted: {used_sec:.2f}s >= {self.cumulative_cap_sec:.2f}s")

            eff_budget = min(self.attempt_cap_sec, rem_cum)
            attempt_dir.mkdir(parents=True, exist_ok=False)

            conn.execute(
                """
                INSERT INTO attempts (
                    run_id, pipeline_id, fold_id, attempt_id, attempt_dir, state, attempt_budget_sec, started_monotonic
                ) VALUES (?, ?, ?, ?, ?, 'RESERVED', ?, ?)
                """,
                (run_id, pipeline_id, int(fold_id), attempt_id, str(attempt_dir), eff_budget, t_mono),
            )
            conn.execute(
                """
                INSERT INTO capacity_reservations (
                    pipeline_id, fold_id, reserved_slots, reserved_artifacts, reserved_evals, reserved_rows, reserved_sec, active
                ) VALUES (?, ?, 1, 1, 17, ?, ?, 1)
                """,
                (pipeline_id, int(fold_id), int(expected_rows), eff_budget),
            )
            conn.execute(
                """
                INSERT INTO lifecycle_events (pipeline_id, fold_id, attempt_id, prev_state, new_state, event_utc, detail)
                VALUES (?, ?, ?, NULL, 'RESERVED', ?, ?)
                """,
                (pipeline_id, int(fold_id), attempt_id, now_utc, f"Reserved budget={eff_budget:.2f}s rows={expected_rows}"),
            )
            conn.commit()
        return t_mono

    def remaining_deadline_sec(self, pipeline_id: str, fold_id: int, *, now_monotonic: Optional[float] = None) -> float:
        slot = self.get_slot(pipeline_id, fold_id)
        if slot is None:
            raise BudgetLedgerError(f"Missing slot ({pipeline_id}, fold={fold_id})")
        if slot["state"] in TERMINAL_STATES:
            raise BudgetLedgerError(f"Slot ({pipeline_id}, fold={fold_id}) already terminal: {slot['state']}")
        t_mono = float(time.monotonic() if now_monotonic is None else now_monotonic)
        elapsed = max(0.0, t_mono - slot["started_monotonic"])
        return max(0.0, slot["attempt_budget_sec"] - elapsed)

    def transition_state(
        self,
        pipeline_id: str,
        fold_id: int,
        new_state: str,
        *,
        elapsed_sec: Optional[float] = None,
        failure_reason: Optional[str] = None,
        detail: Optional[str] = None,
    ) -> None:
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute(
                "SELECT attempt_id, state, elapsed_sec FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if row is None:
                raise BudgetLedgerError(f"Missing slot ({pipeline_id}, fold={fold_id})")
            attempt_id, cur_state, cur_elapsed = row[0], row[1], float(row[2])
            if cur_state in TERMINAL_STATES:
                raise BudgetLedgerError(f"Terminal state immutable: {cur_state} -> {new_state}")
            if new_state not in VALID_TRANSITIONS.get(cur_state, set()):
                raise BudgetLedgerError(f"Invalid lifecycle transition: {cur_state} -> {new_state}")
            if new_state == "ACCEPTED":
                raise BudgetLedgerError("Use commit_acceptance_transaction() for ACCEPTED")

            new_elapsed = cur_elapsed if elapsed_sec is None else float(elapsed_sec)
            conn.execute(
                "UPDATE attempts SET state=?, elapsed_sec=?, failure_reason=? WHERE pipeline_id=? AND fold_id=?",
                (new_state, new_elapsed, failure_reason, pipeline_id, int(fold_id)),
            )
            if new_state in TERMINAL_STATES:
                conn.execute(
                    "UPDATE capacity_reservations SET active=0 WHERE pipeline_id=? AND fold_id=?",
                    (pipeline_id, int(fold_id)),
                )
            conn.execute(
                """
                INSERT INTO lifecycle_events (pipeline_id, fold_id, attempt_id, prev_state, new_state, event_utc, detail)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (pipeline_id, int(fold_id), attempt_id, cur_state, new_state, now_utc, detail or failure_reason),
            )
            conn.commit()

    def commit_acceptance_transaction(
        self,
        pipeline_id: str,
        fold_id: int,
        *,
        elapsed_sec: float,
        prediction_rows: int,
        artifact_sha256: str,
        scored_predictions_sha256: str,
        gate_report_sha256: str,
    ) -> Dict[str, Any]:
        """Durable G16 transaction + independent post-commit read-only verification."""
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute(
                "SELECT attempt_id, state FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if row is None:
                raise BudgetLedgerError(f"Missing slot ({pipeline_id}, fold={fold_id})")
            attempt_id, cur_state = row[0], row[1]
            if cur_state != "PREACCEPTANCE_VERIFIED":
                raise BudgetLedgerError(f"Cannot commit ACCEPTED from state={cur_state}; must be PREACCEPTANCE_VERIFIED")

            other = conn.execute(
                "SELECT COALESCE(SUM(elapsed_sec), 0.0), COALESCE(SUM(prediction_rows), 0) FROM attempts WHERE NOT (pipeline_id=? AND fold_id=?)",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if float(other[0]) + float(elapsed_sec) > self.cumulative_cap_sec:
                raise BudgetLedgerError("Cumulative time cap exceeded on acceptance commit")
            if int(other[1]) + int(prediction_rows) > self.max_prediction_rows:
                raise BudgetLedgerError("Prediction row cap exceeded on acceptance commit")

            conn.execute(
                """
                UPDATE attempts
                SET state='ACCEPTED', elapsed_sec=?, prediction_rows=?, accepted=1,
                    artifact_sha256=?, scored_predictions_sha256=?, gate_report_sha256=?
                WHERE pipeline_id=? AND fold_id=?
                """,
                (float(elapsed_sec), int(prediction_rows), artifact_sha256, scored_predictions_sha256, gate_report_sha256, pipeline_id, int(fold_id)),
            )
            conn.execute(
                "UPDATE capacity_reservations SET active=0 WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            )
            conn.execute(
                """
                INSERT INTO lifecycle_events (pipeline_id, fold_id, attempt_id, prev_state, new_state, event_utc, detail)
                VALUES (?, ?, ?, 'PREACCEPTANCE_VERIFIED', 'ACCEPTED', ?, ?)
                """,
                (pipeline_id, int(fold_id), attempt_id, now_utc, f"pred_sha256={scored_predictions_sha256}"),
            )
            conn.commit()

        # Post-commit verification via fresh read-only connection
        verified_slot = self.get_slot(pipeline_id, fold_id)
        if (
            verified_slot is None
            or verified_slot["state"] != "ACCEPTED"
            or verified_slot["accepted"] != 1
            or verified_slot["scored_predictions_sha256"] != scored_predictions_sha256
            or verified_slot["artifact_sha256"] != artifact_sha256
        ):
            raise BudgetLedgerError(f"Post-commit read-only verification failed for ({pipeline_id}, fold={fold_id})")
        return verified_slot

    def export_attempts_df(self) -> pd.DataFrame:
        with self._connect(readonly=True) as conn:
            return pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn)

    def export_lifecycle_df(self) -> pd.DataFrame:
        with self._connect(readonly=True) as conn:
            return pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn)

    def export_reservations_df(self) -> pd.DataFrame:
        with self._connect(readonly=True) as conn:
            return pd.read_sql_query("SELECT * FROM capacity_reservations ORDER BY id", conn)
