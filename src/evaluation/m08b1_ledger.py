"""M08B1 12-state persistent scientific budget ledger, strict operation caps, and immutable transactions."""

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


class M08B1LedgerError(RuntimeError):
    """Raised on ledger, cap, identity, immutability, overrun, or publication violation."""


M08B1_STATES = (
    "REGISTERED",
    "RESERVED",
    "INPUT_IDENTITY_VERIFIED",
    "FITTING_OR_CONTEXT_CONSTRUCTION",
    "FITTED_STATE_READY",
    "NUMERICAL_VERIFICATION",
    "G08_PASSED",
    "SCIENTIFIC_INFERENCE",
    "SCORING",
    "PRECOMMIT_VERIFIED",
    "ACCEPTANCE_COMMITTED",
    "FINALIZATION_VERIFIED",
)

TERMINAL_FAILURE_STATES = (
    "FAILED_INPUT_IDENTITY",
    "FAILED_FITTING_OR_CONTEXT",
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
    if path.exists():
        raise M08B1LedgerError(f"Immutable file overwrite forbidden: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return sha256_file(path)


class M08B1ScientificLedger:
    """SQLite persistent scientific budget & 12-state lifecycle for M08B1."""

    def __init__(
        self,
        db_path: Path,
        *,
        run_id: str,
        allowlist_sha256: str,
        max_attempts: int = 60,
        max_non_fm03_fits: int = 55,
        max_fm03_primary_contexts: int = 5,
        max_fm03_total_contexts: int = 10,
        max_eval_conditions: int = 1020,
        max_new_predictions: int = 3895992,
        cumulative_cap_sec: float = 57600.0,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.run_id = run_id
        self.allowlist_sha256 = allowlist_sha256
        self.max_attempts = int(max_attempts)
        self.max_non_fm03_fits = int(max_non_fm03_fits)
        self.max_fm03_primary_contexts = int(max_fm03_primary_contexts)
        self.max_fm03_total_contexts = int(max_fm03_total_contexts)
        self.max_eval_conditions = int(max_eval_conditions)
        self.max_new_predictions = int(max_new_predictions)
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise M08B1LedgerError(f"Missing initialized ledger: {self.db_path}")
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
                raise M08B1LedgerError(f"SQLite integrity check failed: {res}")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise M08B1LedgerError(f"SQLite error: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    slot_id TEXT NOT NULL UNIQUE,
                    pipeline_id TEXT NOT NULL,
                    model_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    reserved_sec REAL NOT NULL DEFAULT 0.0,
                    started_monotonic REAL,
                    started_utc TEXT NOT NULL DEFAULT 'NOT_RECORDED',
                    precommit_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    complete_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    non_fm03_fits_started INTEGER NOT NULL DEFAULT 0,
                    non_fm03_fits_completed INTEGER NOT NULL DEFAULT 0,
                    fm03_primary_ctx_started INTEGER NOT NULL DEFAULT 0,
                    fm03_total_ctx_completed INTEGER NOT NULL DEFAULT 0,
                    eval_conditions INTEGER NOT NULL DEFAULT 0,
                    new_predictions INTEGER NOT NULL DEFAULT 0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    published INTEGER NOT NULL DEFAULT 0,
                    finalized INTEGER NOT NULL DEFAULT 0,
                    precommit_gate_sha256 TEXT,
                    transaction_sha256 TEXT,
                    postcommit_sha256 TEXT,
                    publication_sha256 TEXT,
                    accounting_sha256 TEXT,
                    scored_predictions_sha256 TEXT
                );
                CREATE TABLE IF NOT EXISTS lifecycle_events (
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

    def _log_event(self, conn: sqlite3.Connection, slot_id: str, event_type: str, from_state: Optional[str], to_state: Optional[str], detail: str = "") -> None:
        conn.execute(
            "INSERT INTO lifecycle_events(slot_id, event_type, from_state, to_state, event_utc, detail) VALUES (?, ?, ?, ?, ?, ?)",
            (slot_id, event_type, from_state, to_state, dt.datetime.now(dt.timezone.utc).isoformat(), detail),
        )

    def register_slot(self, slot_id: str, *, pipeline_id: str, model_id: str, fold_id: int, attempt_budget_sec: float) -> None:
        with self._connect() as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
            if cnt >= self.max_attempts:
                raise M08B1LedgerError(f"Primary attempt cap exceeded: {cnt} >= {self.max_attempts}")
            if conn.execute("SELECT 1 FROM attempts WHERE slot_id=?", (slot_id,)).fetchone() is not None:
                raise M08B1LedgerError(f"Duplicate slot forbidden (zero retries): {slot_id}")
            conn.execute(
                "INSERT INTO attempts(slot_id, pipeline_id, model_id, fold_id, state, attempt_budget_sec) VALUES (?, ?, ?, ?, 'REGISTERED', ?)",
                (slot_id, pipeline_id, model_id, int(fold_id), float(attempt_budget_sec)),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", None, "REGISTERED", f"budget={attempt_budget_sec}")
            conn.commit()

    def reserve_slot(self, slot_id: str, *, started_monotonic: Optional[float] = None) -> float:
        t0 = float(time.monotonic() if started_monotonic is None else started_monotonic)
        with self._connect() as conn:
            unresolved = conn.execute(
                "SELECT slot_id FROM attempts WHERE state IN ('RESERVED','INPUT_IDENTITY_VERIFIED','FITTING_OR_CONTEXT_CONSTRUCTION','FITTED_STATE_READY','NUMERICAL_VERIFICATION','G08_PASSED','SCIENTIFIC_INFERENCE','SCORING','PRECOMMIT_VERIFIED','ACCEPTANCE_COMMITTED') AND slot_id != ?",
                (slot_id,),
            ).fetchall()
            if unresolved:
                raise M08B1LedgerError(f"Unresolved prior attempts block new reservation: {unresolved}")

            row = conn.execute("SELECT state, attempt_budget_sec FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise M08B1LedgerError(f"Unregistered slot: {slot_id}")
            if row[0] != "REGISTERED":
                raise M08B1LedgerError(f"Cannot reserve slot {slot_id} in state {row[0]}")
            used_sec = float(conn.execute("SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM attempts").fetchone()[0])
            remaining_cum = self.cumulative_cap_sec - used_sec
            if remaining_cum <= 0.0:
                raise M08B1LedgerError(f"Cumulative cap exhausted: {used_sec:.2f} >= {self.cumulative_cap_sec:.2f}")
            res_sec = min(float(row[1]), remaining_cum)
            started_utc = dt.datetime.now(dt.timezone.utc).isoformat()
            conn.execute(
                "UPDATE attempts SET state='RESERVED', reserved_sec=?, started_monotonic=?, started_utc=? WHERE slot_id=?",
                (res_sec, t0, started_utc, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "REGISTERED", "RESERVED", f"reserved_sec={res_sec:.2f}")
            conn.commit()
        return t0

    def transition(self, slot_id: str, to_state: str, detail: str = "") -> None:
        with self._connect() as conn:
            row = conn.execute("SELECT state FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None:
                raise M08B1LedgerError(f"Unknown slot: {slot_id}")
            cur_state = row[0]
            if to_state not in M08B1_STATES and to_state not in TERMINAL_FAILURE_STATES:
                raise M08B1LedgerError(f"Invalid state: {to_state}")
            if cur_state in TERMINAL_FAILURE_STATES:
                raise M08B1LedgerError(f"Terminal failure state {cur_state} is immutable for {slot_id}")
            if to_state in M08B1_STATES and cur_state in M08B1_STATES:
                if M08B1_STATES.index(to_state) != M08B1_STATES.index(cur_state) + 1:
                    raise M08B1LedgerError(f"Invalid lifecycle transition {cur_state} -> {to_state} for {slot_id}")
            conn.execute("UPDATE attempts SET state=? WHERE slot_id=?", (to_state, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", cur_state, to_state, detail)
            conn.commit()

    def record_operations(
        self,
        slot_id: str,
        *,
        non_fm03_fits_started: int = 0,
        non_fm03_fits_completed: int = 0,
        fm03_primary_ctx_started: int = 0,
        fm03_total_ctx_completed: int = 0,
        eval_conditions: int = 0,
        new_predictions: int = 0,
    ) -> None:
        if fm03_total_ctx_completed > 2:
            raise M08B1LedgerError(f"FM03 contexts per fold > 2 forbidden: {fm03_total_ctx_completed}")
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE attempts
                SET non_fm03_fits_started=?, non_fm03_fits_completed=?,
                    fm03_primary_ctx_started=?, fm03_total_ctx_completed=?,
                    eval_conditions=?, new_predictions=?
                WHERE slot_id=?
                """,
                (
                    int(non_fm03_fits_started),
                    int(non_fm03_fits_completed),
                    int(fm03_primary_ctx_started),
                    int(fm03_total_ctx_completed),
                    int(eval_conditions),
                    int(new_predictions),
                    slot_id,
                ),
            )
            t = conn.execute(
                """
                SELECT COALESCE(SUM(non_fm03_fits_started),0),
                       COALESCE(SUM(fm03_primary_ctx_started),0),
                       COALESCE(SUM(fm03_total_ctx_completed),0),
                       COALESCE(SUM(eval_conditions),0),
                       COALESCE(SUM(new_predictions),0)
                FROM attempts
                """
            ).fetchone()
            conn.commit()
        fits_s, fm_p, fm_tot, evs, preds = [int(x) for x in t]
        if fits_s > self.max_non_fm03_fits:
            raise M08B1LedgerError(f"Non-FM03 fit cap exceeded: {fits_s} > {self.max_non_fm03_fits}")
        if fm_p > self.max_fm03_primary_contexts:
            raise M08B1LedgerError(f"FM03 primary context cap exceeded: {fm_p} > {self.max_fm03_primary_contexts}")
        if fm_tot > self.max_fm03_total_contexts:
            raise M08B1LedgerError(f"FM03 total context cap exceeded: {fm_tot} > {self.max_fm03_total_contexts}")
        if evs > self.max_eval_conditions:
            raise M08B1LedgerError(f"Eval condition cap exceeded: {evs} > {self.max_eval_conditions}")
        if preds > self.max_new_predictions:
            raise M08B1LedgerError(f"New prediction cap exceeded: {preds} > {self.max_new_predictions}")

    def check_deadline(self, slot_id: str, *, now_monotonic: Optional[float] = None, phase: str = "precommit") -> float:
        now = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            row = conn.execute("SELECT started_monotonic, reserved_sec, state FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] is None:
                raise M08B1LedgerError(f"Missing reservation for {slot_id}")
            elapsed = max(0.0, now - float(row[0]))
            budget = float(row[1])
            if elapsed > budget:
                conn.execute(
                    "UPDATE attempts SET state='FAILED_RESOURCE_OR_RUNTIME', precommit_elapsed_sec=?, complete_elapsed_sec=? WHERE slot_id=?",
                    (elapsed, elapsed, slot_id),
                )
                self._log_event(conn, slot_id, "OVERRUN_REJECTED", row[2], "FAILED_RESOURCE_OR_RUNTIME", f"phase={phase} elapsed={elapsed:.3f}s > {budget:.3f}s")
                conn.commit()
                raise M08B1LedgerError(f"Wall-clock overrun ({phase}) for {slot_id}: {elapsed:.2f}s > {budget:.2f}s")
            if phase == "precommit":
                conn.execute("UPDATE attempts SET precommit_elapsed_sec=? WHERE slot_id=?", (elapsed, slot_id))
                conn.commit()
        return elapsed

    def commit_and_finalize(
        self,
        slot_id: str,
        *,
        attempt_dir: Path,
        precommit_payload: Dict[str, Any],
        tx_payload: Dict[str, Any],
        postcommit_payload: Dict[str, Any],
        pub_payload: Dict[str, Any],
        scored_predictions_sha256: str,
        now_monotonic: Optional[float] = None,
    ) -> Dict[str, Any]:
        pre_elapsed = self.check_deadline(slot_id, now_monotonic=now_monotonic, phase="precommit")
        with self._connect() as conn:
            row = conn.execute("SELECT state, accepted, published FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] != "PRECOMMIT_VERIFIED" or int(row[1]) != 0:
                raise M08B1LedgerError(f"Invalid state for commit: {slot_id} -> {row}")

        pre_sha = write_immutable_json(attempt_dir / "gate_precommit.json", precommit_payload)
        tx_sha = write_immutable_json(attempt_dir / "acceptance_transaction_record.json", tx_payload)

        with self._connect() as conn:
            conn.execute(
                "UPDATE attempts SET state='ACCEPTANCE_COMMITTED', accepted=1, precommit_gate_sha256=?, transaction_sha256=?, scored_predictions_sha256=? WHERE slot_id=?",
                (pre_sha, tx_sha, scored_predictions_sha256, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "PRECOMMIT_VERIFIED", "ACCEPTANCE_COMMITTED", f"tx_sha={tx_sha}")
            conn.commit()

        # Verify committed bytes
        assert sha256_file(attempt_dir / "gate_precommit.json") == pre_sha
        assert sha256_file(attempt_dir / "acceptance_transaction_record.json") == tx_sha

        post_sha = write_immutable_json(attempt_dir / "gate_postcommit_verification.json", postcommit_payload)
        pub_sha = write_immutable_json(attempt_dir / "publication_verification.json", pub_payload)

        now_fin = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            t0 = float(conn.execute("SELECT started_monotonic, reserved_sec FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()[0])
            comp_elapsed = max(0.0, now_fin - t0)
            acc_payload = {
                "slot_id": slot_id,
                "precommit_elapsed_sec": pre_elapsed,
                "complete_elapsed_sec": comp_elapsed,
                "precommit_sha256": pre_sha,
                "transaction_sha256": tx_sha,
                "postcommit_sha256": post_sha,
                "publication_sha256": pub_sha,
            }
            acc_sha = write_immutable_json(attempt_dir / "complete_attempt_accounting.json", acc_payload)
            conn.execute(
                "UPDATE attempts SET state='FINALIZATION_VERIFIED', published=1, finalized=1, complete_elapsed_sec=?, postcommit_sha256=?, publication_sha256=?, accounting_sha256=? WHERE slot_id=?",
                (comp_elapsed, post_sha, pub_sha, acc_sha, slot_id),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", "ACCEPTANCE_COMMITTED", "FINALIZATION_VERIFIED", f"complete_elapsed={comp_elapsed:.3f}s")
            conn.commit()
        return {"precommit_sha256": pre_sha, "transaction_sha256": tx_sha, "postcommit_sha256": post_sha, "publication_sha256": pub_sha, "accounting_sha256": acc_sha, "complete_elapsed_sec": comp_elapsed}

    def export_tables(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        with self._connect(readonly=True) as conn:
            pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn).to_csv(out_dir / "M08B1_ATTEMPT_REGISTER.csv", index=False)
            pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn).to_csv(out_dir / "M08B1_LIFECYCLE_EVENTS.csv", index=False)
