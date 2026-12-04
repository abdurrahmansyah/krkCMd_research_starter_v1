"""M08B2 Persistent Synthetic & Scientific Ledgers with Worker-Level Operation Accounting."""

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


class M08B2LedgerError(RuntimeError):
    """Raised on ledger, cap, immutability, overrun, or publication violation."""


M08B2_STATES = (
    "REGISTERED",
    "RESERVED",
    "INPUT_IDENTITY_VERIFIED",
    "FITTING_OR_CONTEXT_STARTED",
    "FITTING_OR_CONTEXT_RETURNED",
    "PERSISTENCE_VERIFIED",
    "NUMERICAL_PROBES_RUNNING",
    "G08_PASSED",
    "SCIENTIFIC_INFERENCE",
    "SCORING",
    "PRECOMMIT_VERIFIED",
    "ACCEPTANCE_COMMITTED",
    "PUBLISHED",
    "FINALIZATION_VERIFIED",
)

TERMINAL_FAILURE_STATES = (
    "BLOCKED_PREFLIGHT",
    "BLOCKED_FROZEN_CONTRACT",
    "BLOCKED_INPUT_IDENTITY",
    "BLOCKED_RESOURCE_FEASIBILITY",
    "BLOCKED_BUDGET",
    "FAILED_FITTING",
    "FAILED_CONTEXT",
    "FAILED_PERSISTENCE",
    "FAILED_G08",
    "FAILED_INFERENCE",
    "FAILED_RESOURCE",
    "FAILED_ACCEPTANCE",
    "FAILED_FINALIZATION",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_immutable_json(path: Path, payload: Dict[str, Any]) -> str:
    if path.exists():
        raise M08B2LedgerError(f"Immutable file overwrite forbidden: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return sha256_file(path)


class M08B2SyntheticBudgetLedger:
    """Separate SQLite ledger for bounded synthetic readiness (max 8 jobs, 600s/job, 3600s total)."""

    def __init__(self, db_path: Path, *, run_id: str, max_jobs: int = 8, cumulative_cap_sec: float = 3600.0, require_existing: bool = False) -> None:
        self.db_path = Path(db_path)
        self.run_id = run_id
        self.max_jobs = int(max_jobs)
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise M08B2LedgerError(f"Missing synthetic ledger: {self.db_path}")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS synthetic_jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    job_id TEXT NOT NULL UNIQUE,
                    model_id TEXT NOT NULL,
                    state TEXT NOT NULL,
                    budget_sec REAL NOT NULL,
                    started_monotonic REAL,
                    elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    passed INTEGER NOT NULL DEFAULT 0,
                    detail TEXT
                );
                """
            )
            conn.commit()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
        try:
            res = conn.execute("PRAGMA integrity_check;").fetchone()
            if not res or res[0] != "ok":
                raise M08B2LedgerError(f"SQLite integrity check failed: {res}")
            yield conn
        finally:
            conn.close()

    def start_job(self, job_id: str, *, model_id: str, budget_sec: float = 600.0) -> float:
        t0 = time.monotonic()
        with self._connect() as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM synthetic_jobs").fetchone()[0]
            if cnt >= self.max_jobs:
                raise M08B2LedgerError(f"Synthetic job cap exceeded: {cnt} >= {self.max_jobs}")
            if conn.execute("SELECT 1 FROM synthetic_jobs WHERE job_id=?", (job_id,)).fetchone() is not None:
                raise M08B2LedgerError(f"Duplicate synthetic job forbidden (zero retries): {job_id}")
            used = float(conn.execute("SELECT COALESCE(SUM(elapsed_sec), 0.0) FROM synthetic_jobs").fetchone()[0])
            if used + budget_sec > self.cumulative_cap_sec + 1e-6:
                raise M08B2LedgerError(f"Synthetic cumulative budget exhausted: {used:.2f} + {budget_sec:.2f} > {self.cumulative_cap_sec:.2f}")
            conn.execute(
                "INSERT INTO synthetic_jobs(job_id, model_id, state, budget_sec, started_monotonic) VALUES (?, ?, 'RUNNING', ?, ?)",
                (job_id, model_id, float(budget_sec), t0),
            )
            conn.commit()
        return t0

    def finish_job(self, job_id: str, *, passed: bool, detail: str = "", elapsed_override: Optional[float] = None) -> float:
        now = time.monotonic()
        with self._connect() as conn:
            t0 = float(conn.execute("SELECT started_monotonic FROM synthetic_jobs WHERE job_id=?", (job_id,)).fetchone()[0])
            elapsed = max(1e-6, (now - t0) if elapsed_override is None else float(elapsed_override))
            state = "COMPLETED_PASS" if passed else "FAILED"
            conn.execute(
                "UPDATE synthetic_jobs SET state=?, elapsed_sec=?, passed=?, detail=? WHERE job_id=?",
                (state, elapsed, 1 if passed else 0, detail, job_id),
            )
            conn.commit()
        return elapsed

    def export_tables(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            df = pd.read_sql_query("SELECT * FROM synthetic_jobs ORDER BY id", conn)
        df.to_csv(out_dir / "M08B2_SYNTHETIC_JOB_RESULTS.csv", index=False)


class M08B2ScientificBudgetLedger:
    """SQLite persistent scientific budget & 14-state lifecycle for M08B2 LOSO."""

    def __init__(
        self,
        db_path: Path,
        *,
        run_id: str,
        allowlist_sha256: str,
        max_slots: int = 32,
        max_non_fm03_fits: int = 28,
        max_fm03_primary_contexts: int = 4,
        max_fm03_total_contexts: int = 8,
        max_eval_conditions: int = 544,
        max_new_predictions: int = 2597328,
        cumulative_cap_sec: float = 43200.0,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.run_id = run_id
        self.allowlist_sha256 = allowlist_sha256
        self.max_slots = int(max_slots)
        self.max_non_fm03_fits = int(max_non_fm03_fits)
        self.max_fm03_primary_contexts = int(max_fm03_primary_contexts)
        self.max_fm03_total_contexts = int(max_fm03_total_contexts)
        self.max_eval_conditions = int(max_eval_conditions)
        self.max_new_predictions = int(max_new_predictions)
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise M08B2LedgerError(f"Missing initialized scientific ledger: {self.db_path}")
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
                raise M08B2LedgerError(f"SQLite integrity check failed: {res}")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise M08B2LedgerError(f"SQLite error: {exc}") from exc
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
                    heldout_series TEXT NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    reserved_sec REAL NOT NULL DEFAULT 0.0,
                    started_monotonic REAL,
                    started_utc TEXT NOT NULL DEFAULT 'NOT_RECORDED',
                    precommit_elapsed_sec REAL,
                    complete_elapsed_sec REAL,
                    fit_started INTEGER NOT NULL DEFAULT 0,
                    fit_returned INTEGER NOT NULL DEFAULT 0,
                    fm03_primary_ctx_started INTEGER NOT NULL DEFAULT 0,
                    fm03_total_ctx_completed INTEGER NOT NULL DEFAULT 0,
                    loads_started INTEGER NOT NULL DEFAULT 0,
                    loads_verified INTEGER NOT NULL DEFAULT 0,
                    probe_calls_completed INTEGER NOT NULL DEFAULT 0,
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
                    disposition_sha256 TEXT,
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

    def register_slot(self, slot_id: str, *, pipeline_id: str, model_id: str, fold_id: int, heldout_series: str, attempt_budget_sec: float) -> None:
        with self._connect() as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM attempts").fetchone()[0]
            if cnt >= self.max_slots:
                raise M08B2LedgerError(f"Scientific slot cap exceeded: {cnt} >= {self.max_slots}")
            if conn.execute("SELECT 1 FROM attempts WHERE slot_id=?", (slot_id,)).fetchone() is not None:
                raise M08B2LedgerError(f"Duplicate slot forbidden (zero retries): {slot_id}")
            conn.execute(
                "INSERT INTO attempts(slot_id, pipeline_id, model_id, fold_id, heldout_series, state, attempt_budget_sec) VALUES (?, ?, ?, ?, ?, 'REGISTERED', ?)",
                (slot_id, pipeline_id, model_id, int(fold_id), heldout_series, float(attempt_budget_sec)),
            )
            self._log_event(conn, slot_id, "STATE_TRANSITION", None, "REGISTERED", f"budget={attempt_budget_sec}")
            conn.commit()

    def reserve_slot(self, slot_id: str, *, started_monotonic: Optional[float] = None) -> float:
        t0 = float(time.monotonic() if started_monotonic is None else started_monotonic)
        with self._connect() as conn:
            unresolved = conn.execute(
                "SELECT slot_id FROM attempts WHERE state NOT IN ('REGISTERED','FINALIZATION_VERIFIED','BLOCKED_PREFLIGHT','BLOCKED_FROZEN_CONTRACT','BLOCKED_INPUT_IDENTITY','BLOCKED_RESOURCE_FEASIBILITY','BLOCKED_BUDGET','FAILED_FITTING','FAILED_CONTEXT','FAILED_PERSISTENCE','FAILED_G08','FAILED_INFERENCE','FAILED_RESOURCE','FAILED_ACCEPTANCE','FAILED_FINALIZATION') AND slot_id != ?",
                (slot_id,),
            ).fetchall()
            if unresolved:
                raise M08B2LedgerError(f"Unresolved prior reservation blocks {slot_id}: {unresolved}")
            row = conn.execute("SELECT state, attempt_budget_sec FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] != "REGISTERED":
                raise M08B2LedgerError(f"Cannot reserve slot {slot_id}: {row}")
            used = float(conn.execute("SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM attempts").fetchone()[0])
            remaining = self.cumulative_cap_sec - used
            if remaining <= 0.0:
                raise M08B2LedgerError(f"Cumulative cap exhausted: {used:.2f} >= {self.cumulative_cap_sec:.2f}")
            res_sec = min(float(row[1]), remaining)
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
                raise M08B2LedgerError(f"Unknown slot: {slot_id}")
            cur = row[0]
            if cur in TERMINAL_FAILURE_STATES or cur == "FINALIZATION_VERIFIED":
                raise M08B2LedgerError(f"Terminal state {cur} is immutable for {slot_id}")
            if to_state in M08B2_STATES and cur in M08B2_STATES:
                if M08B2_STATES.index(to_state) != M08B2_STATES.index(cur) + 1:
                    raise M08B2LedgerError(f"Invalid transition {cur} -> {to_state} for {slot_id}")
            elif to_state not in TERMINAL_FAILURE_STATES:
                raise M08B2LedgerError(f"Invalid target state: {to_state}")
            conn.execute("UPDATE attempts SET state=? WHERE slot_id=?", (to_state, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", cur, to_state, detail)
            conn.commit()

    def record_operations(
        self,
        slot_id: str,
        *,
        fit_started: int = 0,
        fit_returned: int = 0,
        fm03_primary_ctx_started: int = 0,
        fm03_total_ctx_completed: int = 0,
        loads_started: int = 0,
        loads_verified: int = 0,
        probe_calls_completed: int = 0,
        eval_conditions: int = 0,
        new_predictions: int = 0,
    ) -> None:
        if fm03_total_ctx_completed > 2:
            raise M08B2LedgerError(f"FM03 contexts per fold > 2 forbidden: {fm03_total_ctx_completed}")
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE attempts
                SET fit_started=?, fit_returned=?, fm03_primary_ctx_started=?, fm03_total_ctx_completed=?,
                    loads_started=?, loads_verified=?, probe_calls_completed=?, eval_conditions=?, new_predictions=?
                WHERE slot_id=?
                """,
                (int(fit_started), int(fit_returned), int(fm03_primary_ctx_started), int(fm03_total_ctx_completed), int(loads_started), int(loads_verified), int(probe_calls_completed), int(eval_conditions), int(new_predictions), slot_id),
            )
            t = conn.execute(
                "SELECT COALESCE(SUM(fit_started),0), COALESCE(SUM(fm03_primary_ctx_started),0), COALESCE(SUM(fm03_total_ctx_completed),0), COALESCE(SUM(eval_conditions),0), COALESCE(SUM(new_predictions),0) FROM attempts"
            ).fetchone()
            conn.commit()
        if int(t[0]) > self.max_non_fm03_fits:
            raise M08B2LedgerError(f"Non-FM03 fit cap exceeded: {t[0]} > {self.max_non_fm03_fits}")
        if int(t[1]) > self.max_fm03_primary_contexts:
            raise M08B2LedgerError(f"FM03 primary ctx cap exceeded: {t[1]} > {self.max_fm03_primary_contexts}")
        if int(t[2]) > self.max_fm03_total_contexts:
            raise M08B2LedgerError(f"FM03 total ctx cap exceeded: {t[2]} > {self.max_fm03_total_contexts}")
        if int(t[3]) > self.max_eval_conditions:
            raise M08B2LedgerError(f"Eval cap exceeded: {t[3]} > {self.max_eval_conditions}")
        if int(t[4]) > self.max_new_predictions:
            raise M08B2LedgerError(f"Prediction cap exceeded: {t[4]} > {self.max_new_predictions}")

    def finalize_failed_attempt_timing(self, slot_id: str, *, failure_state: str, detail: str, now_monotonic: Optional[float] = None) -> float:
        now = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            row = conn.execute("SELECT state, started_monotonic FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[1] is None:
                raise M08B2LedgerError(f"Missing reservation for failed timing: {slot_id}")
            elapsed = max(1e-6, now - float(row[1]))
            cur = row[0]
            if cur not in TERMINAL_FAILURE_STATES and cur != "FINALIZATION_VERIFIED":
                conn.execute("UPDATE attempts SET state=?, complete_elapsed_sec=? WHERE slot_id=?", (failure_state, elapsed, slot_id))
                self._log_event(conn, slot_id, "FAILED_TIMING_RECORDED", cur, failure_state, f"elapsed={elapsed:.4f}s; {detail}")
            conn.commit()
        return elapsed

    def check_deadline(self, slot_id: str, *, now_monotonic: Optional[float] = None, phase: str = "precommit") -> float:
        now = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            row = conn.execute("SELECT started_monotonic, reserved_sec, state FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] is None:
                raise M08B2LedgerError(f"Missing reservation for {slot_id}")
            elapsed = max(0.0, now - float(row[0]))
            budget = float(row[1])
            if elapsed > budget:
                conn.execute("UPDATE attempts SET state='FAILED_RESOURCE', precommit_elapsed_sec=?, complete_elapsed_sec=? WHERE slot_id=?", (elapsed, elapsed, slot_id))
                self._log_event(conn, slot_id, "OVERRUN_REJECTED", row[2], "FAILED_RESOURCE", f"phase={phase} elapsed={elapsed:.3f}s > {budget:.3f}s")
                conn.commit()
                raise M08B2LedgerError(f"Wall-clock overrun ({phase}) for {slot_id}: {elapsed:.2f}s > {budget:.2f}s")
            if phase == "precommit":
                conn.execute("UPDATE attempts SET precommit_elapsed_sec=? WHERE slot_id=?", (elapsed, slot_id))
                conn.commit()
        return elapsed

    def commit_publish_and_finalize(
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
            row = conn.execute("SELECT state, accepted FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()
            if row is None or row[0] != "PRECOMMIT_VERIFIED" or int(row[1]) != 0:
                raise M08B2LedgerError(f"Invalid state for commit: {slot_id} -> {row}")

        pre_sha = write_immutable_json(attempt_dir / "gate_precommit.json", precommit_payload)
        tx_sha = write_immutable_json(attempt_dir / "acceptance_transaction_record.json", {**tx_payload, "precommit_gate_sha256": pre_sha, "scored_predictions_sha256": scored_predictions_sha256})

        with self._connect() as conn:
            conn.execute("UPDATE attempts SET state='ACCEPTANCE_COMMITTED', accepted=1, precommit_gate_sha256=?, transaction_sha256=?, scored_predictions_sha256=? WHERE slot_id=?", (pre_sha, tx_sha, scored_predictions_sha256, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", "PRECOMMIT_VERIFIED", "ACCEPTANCE_COMMITTED", f"tx_sha={tx_sha}")
            conn.commit()

        assert sha256_file(attempt_dir / "gate_precommit.json") == pre_sha
        assert sha256_file(attempt_dir / "acceptance_transaction_record.json") == tx_sha

        post_sha = write_immutable_json(attempt_dir / "gate_postcommit_verification.json", {**postcommit_payload, "transaction_sha256": tx_sha})
        pub_sha = write_immutable_json(attempt_dir / "publication_verification.json", pub_payload)

        with self._connect() as conn:
            conn.execute("UPDATE attempts SET state='PUBLISHED', published=1, postcommit_sha256=?, publication_sha256=? WHERE slot_id=?", (post_sha, pub_sha, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", "ACCEPTANCE_COMMITTED", "PUBLISHED", f"pub_sha={pub_sha}")
            t0 = float(conn.execute("SELECT started_monotonic FROM attempts WHERE slot_id=?", (slot_id,)).fetchone()[0])
            conn.commit()

        now_fin = float(time.monotonic() if now_monotonic is None else now_monotonic)
        comp_elapsed = max(0.0, now_fin - t0)
        acc_sha = write_immutable_json(
            attempt_dir / "complete_attempt_accounting.json",
            {"slot_id": slot_id, "precommit_elapsed_sec": pre_elapsed, "complete_elapsed_sec": comp_elapsed, "precommit_sha256": pre_sha, "transaction_sha256": tx_sha, "postcommit_sha256": post_sha, "publication_sha256": pub_sha},
        )
        disp_sha = write_immutable_json(
            attempt_dir / "final_acceptance_disposition.json",
            {"slot_id": slot_id, "disposition": "FINALIZATION_VERIFIED", "accounting_sha256": acc_sha},
        )
        with self._connect() as conn:
            conn.execute("UPDATE attempts SET state='FINALIZATION_VERIFIED', finalized=1, complete_elapsed_sec=?, accounting_sha256=?, disposition_sha256=? WHERE slot_id=?", (comp_elapsed, acc_sha, disp_sha, slot_id))
            self._log_event(conn, slot_id, "STATE_TRANSITION", "PUBLISHED", "FINALIZATION_VERIFIED", f"complete_elapsed={comp_elapsed:.3f}s")
            conn.commit()
        return {"precommit_sha256": pre_sha, "transaction_sha256": tx_sha, "postcommit_sha256": post_sha, "publication_sha256": pub_sha, "accounting_sha256": acc_sha, "disposition_sha256": disp_sha, "complete_elapsed_sec": comp_elapsed}

    def export_tables(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        with self._connect(readonly=True) as conn:
            pd.read_sql_query("SELECT * FROM attempts ORDER BY id", conn).to_csv(out_dir / "M08B2_ATTEMPT_REGISTER.csv", index=False)
            pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn).to_csv(out_dir / "M08B2_LIFECYCLE_EVENTS.csv", index=False)
