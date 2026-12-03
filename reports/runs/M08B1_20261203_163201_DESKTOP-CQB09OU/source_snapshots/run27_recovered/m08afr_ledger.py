"""M08A-FR 11-state recovery ledger, strict compute/row caps, and immutable gate records."""

from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import hashlib
import json
from pathlib import Path
import sqlite3
import time
from typing import Any, Dict, Iterator, Optional

import pandas as pd


class RecoveryLedgerError(RuntimeError):
    """Raised on recovery ledger, cap, immutability, overrun, or publication failure."""


RECOVERY_STATES = (
    "REGISTERED",
    "RESERVED",
    "PREPARING_OR_RELOADING",
    "PROBE_RUNNING",
    "GATE_G08_VERIFYING",
    "INFERENCING",
    "SCORING",
    "STAGING_COMPLETE",
    "ACCEPTANCE_COMMITTED",
    "PUBLISHED",
    "FINALIZATION_VERIFIED",
)

TERMINAL_FAILURE_STATES = (
    "FAILED_G08",
    "FAILED_RESOURCE_OR_RUNTIME",
    "REJECTED_NOT_ACCEPTED",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_immutable_json(path: Path, payload: Dict[str, Any]) -> str:
    """Write JSON exclusively; fail if file already exists."""
    if path.exists():
        raise RecoveryLedgerError(f"Immutable file overwrite forbidden: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return sha256_file(path)


def format_epoch_utc(epoch: Optional[float]) -> str:
    """Return ISO-8601 UTC or NOT_RECORDED when epoch is missing/None."""
    if epoch is None:
        return "NOT_RECORDED"
    return dt.datetime.fromtimestamp(float(epoch), tz=dt.timezone.utc).isoformat()


class M08AFRRecoveryLedger:
    """SQLite recovery ledger enforcing D-025B–D-025G caps and 11-state lifecycle."""

    def __init__(
        self,
        db_path: Path,
        *,
        run_id: str,
        allowlist_sha256: str,
        max_slots: int = 4,
        max_sg06_refits: int = 0,
        max_fm03_context_constructions: int = 6,
        max_sg06_historical_replays: int = 1,
        max_fold_condition_evals: int = 68,
        max_new_predictions: int = 430848,
        cumulative_cap_sec: float = 23400.0,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.run_id = run_id
        self.allowlist_sha256 = allowlist_sha256
        self.max_slots = int(max_slots)
        self.max_sg06_refits = int(max_sg06_refits)
        self.max_fm03_context_constructions = int(max_fm03_context_constructions)
        self.max_sg06_historical_replays = int(max_sg06_historical_replays)
        self.max_fold_condition_evals = int(max_fold_condition_evals)
        self.max_new_predictions = int(max_new_predictions)
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise RecoveryLedgerError(f"Missing initialized recovery ledger: {self.db_path}")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    @contextmanager
    def _connect(self, *, readonly: bool = False) -> Iterator[sqlite3.Connection]:
        conn = None
        try:
            if readonly:
                conn = sqlite3.connect(f"file:{self.db_path.as_posix()}?mode=ro", uri=True, timeout=30.0)
            else:
                conn = sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
            res = conn.execute("PRAGMA integrity_check;").fetchone()
            if not res or res[0] != "ok":
                raise RecoveryLedgerError(f"Integrity check failed: {res}")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise RecoveryLedgerError(f"SQLite error: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS slots (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    slot_id TEXT NOT NULL UNIQUE,
                    pipeline_id TEXT NOT NULL,
                    model_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    recovery_mode TEXT NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    started_monotonic REAL,
                    started_utc TEXT NOT NULL DEFAULT 'NOT_RECORDED',
                    precommit_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    complete_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    sg06_refits INTEGER NOT NULL DEFAULT 0,
                    fm03_context_constructions INTEGER NOT NULL DEFAULT 0,
                    sg06_historical_replays INTEGER NOT NULL DEFAULT 0,
                    eval_conditions INTEGER NOT NULL DEFAULT 0,
                    new_predictions INTEGER NOT NULL DEFAULT 0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    published INTEGER NOT NULL DEFAULT 0,
                    finalized INTEGER NOT NULL DEFAULT 0,
                    precommit_gate_sha256 TEXT,
                    transaction_sha256 TEXT,
                    postcommit_sha256 TEXT,
                    publication_sha256 TEXT,
                    scored_predictions_sha256 TEXT
                );
                CREATE TABLE IF NOT EXISTS slot_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    slot_id TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    from_state TEXT,
                    to_state TEXT,
                    event_utc TEXT NOT NULL,
                    detail TEXT
                );
                """
            )
            conn.commit()

    def _log_event(
        self,
        conn: sqlite3.Connection,
        slot_id: str,
        event_type: str,
        from_state: Optional[str],
        to_state: Optional[str],
        detail: str = "",
    ) -> None:
        conn.execute(
            "INSERT INTO slot_events(slot_id, event_type, from_state, to_state, event_utc, detail) VALUES (?, ?, ?, ?, ?, ?)",
            (slot_id, event_type, from_state, to_state, dt.datetime.now(dt.timezone.utc).isoformat(), detail),
        )

    def register_slot(
        self,
        slot_id: str,
        *,
        pipeline_id: str,
        model_id: str,
        fold_id: int,
        recovery_mode: str,
        attempt_budget_sec: float,
    ) -> None:
        with self._connect() as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM slots").fetchone()[0]
            if cnt >= self.max_slots:
                raise RecoveryLedgerError(f"Slot cap exceeded: {cnt} >= {self.max_slots}")
            existing = conn.execute("SELECT state FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if existing is not None:
                raise RecoveryLedgerError(f"Duplicate slot registration forbidden (zero retries): {slot_id}")
            conn.execute(
                """
                INSERT INTO slots(slot_id, pipeline_id, model_id, fold_id, recovery_mode, state, attempt_budget_sec)
                VALUES (?, ?, ?, ?, ?, 'REGISTERED', ?)
                """,
                (slot_id, pipeline_id, model_id, int(fold_id), recovery_mode, float(attempt_budget_sec)),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", None, "REGISTERED", f"budget={attempt_budget_sec}s")
            conn.commit()

    def reserve_slot(self, slot_id: str, *, started_monotonic: Optional[float] = None) -> float:
        t0 = float(time.monotonic() if started_monotonic is None else started_monotonic)
        with self._connect() as conn:
            row = conn.execute("SELECT state FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise RecoveryLedgerError(f"Unregistered slot: {slot_id}")
            if row[0] != "REGISTERED":
                raise RecoveryLedgerError(f"Cannot reserve slot {slot_id} in state {row[0]} (zero retries allowed)")
            used_sec = conn.execute("SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM slots").fetchone()[0]
            if float(used_sec) >= self.cumulative_cap_sec:
                raise RecoveryLedgerError(f"Cumulative cap reached: {used_sec:.2f} >= {self.cumulative_cap_sec:.2f}")
            started_utc = dt.datetime.now(dt.timezone.utc).isoformat()
            conn.execute(
                "UPDATE slots SET state='RESERVED', started_monotonic=?, started_utc=? WHERE slot_id=?",
                (t0, started_utc, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "REGISTERED", "RESERVED", f"started_utc={started_utc}")
            conn.commit()
        return t0

    def transition(self, slot_id: str, to_state: str, detail: str = "") -> None:
        with self._connect() as conn:
            row = conn.execute("SELECT state FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise RecoveryLedgerError(f"Unknown slot: {slot_id}")
            cur_state = row[0]
            if to_state not in RECOVERY_STATES and to_state not in TERMINAL_FAILURE_STATES:
                raise RecoveryLedgerError(f"Invalid target state: {to_state}")
            if cur_state in TERMINAL_FAILURE_STATES:
                raise RecoveryLedgerError(f"Cannot transition out of terminal failure state {cur_state} for {slot_id}")
            if to_state in RECOVERY_STATES and cur_state in RECOVERY_STATES:
                idx_cur = RECOVERY_STATES.index(cur_state)
                idx_next = RECOVERY_STATES.index(to_state)
                if idx_next != idx_cur + 1:
                    raise RecoveryLedgerError(f"Invalid lifecycle jump {cur_state} -> {to_state} for {slot_id}")
            conn.execute("UPDATE slots SET state=? WHERE slot_id=?", (to_state, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", cur_state, to_state, detail)
            conn.commit()

    def record_counters_and_check_caps(
        self,
        slot_id: str,
        *,
        sg06_refits: int = 0,
        fm03_context_constructions: int = 0,
        sg06_historical_replays: int = 0,
        eval_conditions: int = 0,
        new_predictions: int = 0,
    ) -> None:
        with self._connect() as conn:
            row = conn.execute("SELECT slot_id FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise RecoveryLedgerError(f"Unknown slot: {slot_id}")
            conn.execute(
                """
                UPDATE slots
                SET sg06_refits=?, fm03_context_constructions=?, sg06_historical_replays=?,
                    eval_conditions=?, new_predictions=?
                WHERE slot_id=?
                """,
                (
                    int(sg06_refits),
                    int(fm03_context_constructions),
                    int(sg06_historical_replays),
                    int(eval_conditions),
                    int(new_predictions),
                    slot_id,
                ),
            )
            totals = conn.execute(
                """
                SELECT COALESCE(SUM(sg06_refits), 0),
                       COALESCE(SUM(fm03_context_constructions), 0),
                       COALESCE(SUM(sg06_historical_replays), 0),
                       COALESCE(SUM(eval_conditions), 0),
                       COALESCE(SUM(new_predictions), 0)
                FROM slots
                """
            ).fetchone()
            conn.commit()
        refits, ctxs, replays, evals, preds = [int(x) for x in totals]
        if refits > self.max_sg06_refits:
            raise RecoveryLedgerError(f"SG06 refit cap exceeded: {refits} > {self.max_sg06_refits}")
        if ctxs > self.max_fm03_context_constructions:
            raise RecoveryLedgerError(f"FM03 context cap exceeded: {ctxs} > {self.max_fm03_context_constructions}")
        if replays > self.max_sg06_historical_replays:
            raise RecoveryLedgerError(f"SG06 historical replay cap exceeded: {replays} > {self.max_sg06_historical_replays}")
        if evals > self.max_fold_condition_evals:
            raise RecoveryLedgerError(f"Eval condition cap exceeded: {evals} > {self.max_fold_condition_evals}")
        if preds > self.max_new_predictions:
            raise RecoveryLedgerError(f"New prediction cap exceeded: {preds} > {self.max_new_predictions}")

    def check_deadline_precommit(self, slot_id: str, *, now_monotonic: Optional[float] = None) -> float:
        now = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            row = conn.execute(
                "SELECT started_monotonic, attempt_budget_sec, state FROM slots WHERE slot_id=?",
                (slot_id,),
            ).fetchone()
            if row is None or row[0] is None:
                raise RecoveryLedgerError(f"Missing reservation for {slot_id}")
            elapsed = max(0.0, now - float(row[0]))
            budget = float(row[1])
            other_used = conn.execute(
                "SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM slots WHERE slot_id != ?",
                (slot_id,),
            ).fetchone()[0]
            if elapsed > budget or (float(other_used) + elapsed) > self.cumulative_cap_sec:
                conn.execute(
                    "UPDATE slots SET state='FAILED_RESOURCE_OR_RUNTIME', precommit_elapsed_sec=?, complete_elapsed_sec=? WHERE slot_id=?",
                    (elapsed, elapsed, slot_id),
                )
                self._log_event(
                    conn,
                    slot_id,
                    "OVERRUN_REJECTED",
                    row[2],
                    "FAILED_RESOURCE_OR_RUNTIME",
                    f"precommit_elapsed={elapsed:.3f}s budget={budget:.3f}s",
                )
                conn.commit()
                raise RecoveryLedgerError(f"Wall-clock overrun at precommit for {slot_id}: {elapsed:.2f}s > {budget:.2f}s")
            conn.execute("UPDATE slots SET precommit_elapsed_sec=? WHERE slot_id=?", (elapsed, slot_id))
            conn.commit()
        return elapsed

    def commit_acceptance(
        self,
        slot_id: str,
        *,
        attempt_dir: Path,
        precommit_payload: Dict[str, Any],
        transaction_payload: Dict[str, Any],
        postcommit_payload: Dict[str, Any],
        scored_predictions_sha256: str,
        now_monotonic: Optional[float] = None,
    ) -> Dict[str, str]:
        now = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            row = conn.execute(
                "SELECT started_monotonic, attempt_budget_sec, state, accepted FROM slots WHERE slot_id=?",
                (slot_id,),
            ).fetchone()
            if row is None or row[0] is None:
                raise RecoveryLedgerError(f"Missing slot {slot_id}")
            if row[2] != "STAGING_COMPLETE" or int(row[3]) != 0:
                raise RecoveryLedgerError(f"Invalid state for acceptance commit: {slot_id} state={row[2]} accepted={row[3]}")
            elapsed = max(0.0, now - float(row[0]))
            budget = float(row[1])
            other_used = conn.execute(
                "SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM slots WHERE slot_id != ?",
                (slot_id,),
            ).fetchone()[0]
            if elapsed > budget or (float(other_used) + elapsed) > self.cumulative_cap_sec:
                conn.execute(
                    "UPDATE slots SET state='FAILED_RESOURCE_OR_RUNTIME', complete_elapsed_sec=? WHERE slot_id=?",
                    (elapsed, slot_id),
                )
                self._log_event(
                    conn,
                    slot_id,
                    "OVERRUN_REJECTED",
                    row[2],
                    "FAILED_RESOURCE_OR_RUNTIME",
                    f"complete_elapsed={elapsed:.3f}s budget={budget:.3f}s",
                )
                conn.commit()
                raise RecoveryLedgerError(f"Wall-clock overrun at commit for {slot_id}: {elapsed:.2f}s > {budget:.2f}s")

        pre_sha = write_immutable_json(attempt_dir / "gate_precommit.json", precommit_payload)
        tx_sha = write_immutable_json(attempt_dir / "acceptance_transaction_record.json", transaction_payload)
        post_sha = write_immutable_json(attempt_dir / "gate_postcommit_verification.json", postcommit_payload)

        with self._connect() as conn:
            conn.execute(
                """
                UPDATE slots
                SET state='ACCEPTANCE_COMMITTED', accepted=1, complete_elapsed_sec=?,
                    precommit_gate_sha256=?, transaction_sha256=?, postcommit_sha256=?,
                    scored_predictions_sha256=?
                WHERE slot_id=?
                """,
                (elapsed, pre_sha, tx_sha, post_sha, scored_predictions_sha256, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "STAGING_COMPLETE", "ACCEPTANCE_COMMITTED", f"elapsed={elapsed:.3f}s")
            conn.commit()
        return {"precommit_sha256": pre_sha, "transaction_sha256": tx_sha, "postcommit_sha256": post_sha}

    def mark_published(self, slot_id: str, *, attempt_dir: Path, pub_payload: Dict[str, Any]) -> bool:
        """Idempotently mark slot PUBLISHED and write immutable publication_verification.json."""
        with self._connect() as conn:
            row = conn.execute("SELECT state, accepted, published FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise RecoveryLedgerError(f"Unknown slot: {slot_id}")
            if int(row[1]) != 1:
                raise RecoveryLedgerError(f"Cannot publish unaccepted slot {slot_id}")
            if int(row[2]) == 1:
                self._log_event(conn, slot_id, "IDEMPOTENT_SKIP", row[0], row[0], "Already published")
                conn.commit()
                return False
        pub_sha = write_immutable_json(attempt_dir / "publication_verification.json", pub_payload)
        with self._connect() as conn:
            conn.execute(
                "UPDATE slots SET state='PUBLISHED', published=1, publication_sha256=? WHERE slot_id=?",
                (pub_sha, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "ACCEPTANCE_COMMITTED", "PUBLISHED", f"pub_sha={pub_sha}")
            conn.commit()
        return True

    def mark_finalized(self, slot_id: str, detail: str = "") -> None:
        with self._connect() as conn:
            row = conn.execute("SELECT state, published FROM slots WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] != "PUBLISHED" or int(row[1]) != 1:
                raise RecoveryLedgerError(f"Cannot finalize slot {slot_id} in state {row}")
            conn.execute("UPDATE slots SET state='FINALIZATION_VERIFIED', finalized=1 WHERE slot_id=?", (slot_id,))
            self._log_event(conn, slot_id, "STATE_TRANSITION", "PUBLISHED", "FINALIZATION_VERIFIED", detail)
            conn.commit()

    def export_tables(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        with self._connect(readonly=True) as conn:
            slots_df = pd.read_sql_query("SELECT * FROM slots ORDER BY id", conn)
            events_df = pd.read_sql_query("SELECT * FROM slot_events ORDER BY id", conn)
        slots_df.to_csv(out_dir / "recovery_slots.csv", index=False)
        events_df.to_csv(out_dir / "recovery_events.csv", index=False)
