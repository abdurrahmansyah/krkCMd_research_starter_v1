"""Corrective scientific ledger (immutable precommit/postcommit, idempotent publication, overrun events) & M08A-F diagnostic ledger."""

from __future__ import annotations

from contextlib import contextmanager
import datetime as dt
import hashlib
import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, Iterator, Optional

import pandas as pd


class CorrectiveLedgerError(RuntimeError):
    """Raised on ledger, immutability, reservation, overrun, or publication integrity failure."""


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_immutable_json(path: Path, payload: Dict[str, Any]) -> str:
    """Write JSON exclusively; fail if file already exists (prevents precommit overwrite)."""
    if path.exists():
        raise CorrectiveLedgerError(f"Immutable file overwrite forbidden: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return sha256_file(path)


class M08AFCorrectiveScientificLedger:
    """Versioned corrective scientific ledger fixing all Run 25 gate/publication/overrun findings (D-024D)."""

    def __init__(self, db_path: Path, *, run_id: str, allowlist_sha256: str, cumulative_cap_sec: float = 10800.0, require_existing: bool = False) -> None:
        self.db_path = Path(db_path)
        self.run_id = run_id
        self.allowlist_sha256 = allowlist_sha256
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise CorrectiveLedgerError(f"Missing initialized ledger: {self.db_path}")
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
                raise CorrectiveLedgerError(f"Integrity check failed: {res}")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise CorrectiveLedgerError(f"SQLite error: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    state TEXT NOT NULL,
                    attempt_budget_sec REAL NOT NULL,
                    started_monotonic REAL NOT NULL,
                    precommit_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    complete_elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    accepted INTEGER NOT NULL DEFAULT 0,
                    precommit_gate_sha256 TEXT,
                    artifact_sha256 TEXT,
                    prediction_sha256 TEXT,
                    published INTEGER NOT NULL DEFAULT 0,
                    UNIQUE(pipeline_id, fold_id)
                );
                CREATE TABLE IF NOT EXISTS publication_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pipeline_id TEXT NOT NULL,
                    fold_id INTEGER NOT NULL,
                    event_type TEXT NOT NULL,
                    event_utc TEXT NOT NULL,
                    detail TEXT
                );
                """
            )
            conn.commit()

    def reserve(self, pipeline_id: str, fold_id: int, *, budget_sec: float = 1800.0, now_monotonic: Optional[float] = None) -> float:
        t0 = float(time.monotonic() if now_monotonic is None else now_monotonic)
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            if conn.execute("SELECT 1 FROM attempts WHERE state NOT IN ('ACCEPTED', 'FAILED', 'BLOCKED')").fetchone():
                raise CorrectiveLedgerError("Unresolved non-terminal reservation exists")
            if conn.execute("SELECT 1 FROM attempts WHERE pipeline_id=? AND fold_id=?", (pipeline_id, int(fold_id))).fetchone():
                raise CorrectiveLedgerError(f"Duplicate slot ({pipeline_id}, {fold_id})")
            used = float(conn.execute("SELECT COALESCE(SUM(complete_elapsed_sec), 0.0) FROM attempts").fetchone()[0])
            if used + 1.0 > self.cumulative_cap_sec:
                raise CorrectiveLedgerError("Cumulative budget exhausted")
            conn.execute(
                "INSERT INTO attempts (pipeline_id, fold_id, state, attempt_budget_sec, started_monotonic) VALUES (?, ?, 'RESERVED', ?, ?)",
                (pipeline_id, int(fold_id), min(float(budget_sec), self.cumulative_cap_sec - used), t0),
            )
            conn.commit()
        return t0

    def remaining_sec(self, pipeline_id: str, fold_id: int, *, now_monotonic: Optional[float] = None) -> float:
        with self._connect(readonly=True) as conn:
            row = conn.execute("SELECT attempt_budget_sec, started_monotonic, state FROM attempts WHERE pipeline_id=? AND fold_id=?", (pipeline_id, int(fold_id))).fetchone()
            if not row:
                raise CorrectiveLedgerError("Missing slot")
            if row[2] in {"ACCEPTED", "FAILED", "BLOCKED"}:
                raise CorrectiveLedgerError(f"Slot already terminal: {row[2]}")
            tnow = float(time.monotonic() if now_monotonic is None else now_monotonic)
            return max(0.0, float(row[0]) - max(0.0, tnow - float(row[1])))

    def commit_acceptance(
        self,
        pipeline_id: str,
        fold_id: int,
        *,
        attempt_dir: Path,
        precommit_gate_path: Path,
        artifact_path: Path,
        prediction_path: Path,
        precommit_elapsed_sec: float,
    ) -> Dict[str, Any]:
        """Register immutable precommit hash + evidence hashes in SQLite, then verify via fresh read-only query."""
        pre_sha = sha256_file(precommit_gate_path)
        art_sha = sha256_file(artifact_path)
        pred_sha = sha256_file(prediction_path)

        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute("SELECT state FROM attempts WHERE pipeline_id=? AND fold_id=?", (pipeline_id, int(fold_id))).fetchone()
            if not row or row[0] in {"ACCEPTED", "FAILED", "BLOCKED"}:
                raise CorrectiveLedgerError(f"Invalid state for commit: {row}")
            conn.execute(
                """
                UPDATE attempts SET state='ACCEPTED', accepted=1, precommit_elapsed_sec=?, complete_elapsed_sec=?,
                    precommit_gate_sha256=?, artifact_sha256=?, prediction_sha256=?
                WHERE pipeline_id=? AND fold_id=?
                """,
                (float(precommit_elapsed_sec), float(precommit_elapsed_sec), pre_sha, art_sha, pred_sha, pipeline_id, int(fold_id)),
            )
            conn.commit()

        # Postcommit verification via fresh read-only query + immutable file bytes check
        with self._connect(readonly=True) as conn:
            vrow = conn.execute(
                "SELECT state, precommit_gate_sha256, artifact_sha256, prediction_sha256 FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if not vrow or vrow[0] != "ACCEPTED":
                raise CorrectiveLedgerError("Postcommit read-only state verification failed")
            if vrow[1] != sha256_file(precommit_gate_path) or vrow[2] != sha256_file(artifact_path) or vrow[3] != sha256_file(prediction_path):
                raise CorrectiveLedgerError("Postcommit file bytes mismatch committed SQLite hashes")

        tx_record = {
            "pipeline_id": pipeline_id, "fold_id": int(fold_id),
            "precommit_gate_sha256": pre_sha, "artifact_sha256": art_sha, "prediction_sha256": pred_sha,
            "allowlist_sha256": self.allowlist_sha256, "precommit_elapsed_sec": float(precommit_elapsed_sec),
        }
        write_immutable_json(attempt_dir / "acceptance_transaction_record.json", tx_record)
        write_immutable_json(attempt_dir / "gate_postcommit_verification.json", {"postcommit_verified": True, **tx_record})
        return tx_record

    def publish_idempotent(
        self,
        pipeline_id: str,
        fold_id: int,
        *,
        attempt_dir: Path,
        complete_elapsed_sec: float,
        index_path: Path,
    ) -> Dict[str, Any]:
        """Idempotent publication recovery after commit; records finalization overrun without mutating ACCEPTED."""
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute(
                "SELECT state, attempt_budget_sec, prediction_sha256, published FROM attempts WHERE pipeline_id=? AND fold_id=?",
                (pipeline_id, int(fold_id)),
            ).fetchone()
            if not row or row[0] != "ACCEPTED":
                raise CorrectiveLedgerError(f"Cannot publish unaccepted slot: {row}")
            budget_sec, pred_sha, already_pub = float(row[1]), row[2], int(row[3])
            overrun = float(complete_elapsed_sec) > budget_sec
            if overrun:
                conn.execute(
                    "INSERT INTO publication_events (pipeline_id, fold_id, event_type, event_utc, detail) VALUES (?, ?, 'FINALIZATION_OVERRUN', ?, ?)",
                    (pipeline_id, int(fold_id), now_utc, f"complete_elapsed={complete_elapsed_sec:.2f}s > {budget_sec:.2f}s"),
                )
            conn.execute(
                "UPDATE attempts SET complete_elapsed_sec=?, published=1 WHERE pipeline_id=? AND fold_id=?",
                (float(complete_elapsed_sec), pipeline_id, int(fold_id)),
            )
            conn.execute(
                "INSERT INTO publication_events (pipeline_id, fold_id, event_type, event_utc, detail) VALUES (?, ?, ?, ?, ?)",
                (pipeline_id, int(fold_id), "PUBLISHED_IDEMPOTENT" if already_pub else "PUBLISHED", now_utc, f"pred_sha={pred_sha}"),
            )
            conn.commit()

        pub_verif = {"pipeline_id": pipeline_id, "fold_id": int(fold_id), "published": True, "idempotent_replay": bool(already_pub), "complete_elapsed_sec": float(complete_elapsed_sec)}
        pub_path = attempt_dir / "publication_verification.json"
        if not pub_path.exists():
            write_immutable_json(pub_path, pub_verif)
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(json.dumps(pub_verif, indent=2), encoding="utf-8")
        return pub_verif


class M08AFDiagnosticLedger:
    """Persistent SQLite ledger for the 12 bounded synthetic diagnostic jobs (600s/job, 3600s cumulative)."""

    def __init__(
        self,
        db_path: Path,
        *,
        run_id: str,
        auth_sha256: str,
        manifest_sha256: str,
        max_jobs: int = 12,
        job_cap_sec: float = 600.0,
        cumulative_cap_sec: float = 3600.0,
        require_existing: bool = False,
    ) -> None:
        self.db_path = Path(db_path)
        self.max_jobs = int(max_jobs)
        self.job_cap_sec = float(job_cap_sec)
        self.cumulative_cap_sec = float(cumulative_cap_sec)
        if require_existing and not self.db_path.exists():
            raise CorrectiveLedgerError(f"Missing diagnostic ledger: {self.db_path}")
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        is_new = not self.db_path.exists()
        self._init_db()
        if is_new:
            with self._connect() as conn:
                conn.execute(
                    "INSERT INTO run_metadata (id, run_id, auth_sha256, manifest_sha256, max_jobs, job_cap_sec, cumulative_cap_sec) VALUES (1, ?, ?, ?, ?, ?, ?)",
                    (run_id, auth_sha256, manifest_sha256, self.max_jobs, self.job_cap_sec, self.cumulative_cap_sec),
                )
                conn.commit()

    @contextmanager
    def _connect(self, *, readonly: bool = False) -> Iterator[sqlite3.Connection]:
        conn = None
        try:
            conn = sqlite3.connect(f"file:{self.db_path.as_posix()}?mode=ro", uri=True, timeout=30.0) if readonly else sqlite3.connect(str(self.db_path), timeout=30.0, isolation_level="EXCLUSIVE")
            if conn.execute("PRAGMA integrity_check;").fetchone()[0] != "ok":
                raise CorrectiveLedgerError("Diagnostic ledger integrity_check failed")
            yield conn
        except sqlite3.DatabaseError as exc:
            raise CorrectiveLedgerError(f"Diagnostic SQLite error: {exc}") from exc
        finally:
            if conn is not None:
                conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS run_metadata (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    run_id TEXT NOT NULL,
                    auth_sha256 TEXT NOT NULL,
                    manifest_sha256 TEXT NOT NULL,
                    max_jobs INTEGER NOT NULL,
                    job_cap_sec REAL NOT NULL,
                    cumulative_cap_sec REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    job_id TEXT NOT NULL UNIQUE,
                    model_id TEXT NOT NULL,
                    job_dir TEXT NOT NULL UNIQUE,
                    state TEXT NOT NULL,
                    job_budget_sec REAL NOT NULL,
                    started_monotonic REAL NOT NULL,
                    elapsed_sec REAL NOT NULL DEFAULT 0.0,
                    n_fits INTEGER NOT NULL DEFAULT 0,
                    n_preds INTEGER NOT NULL DEFAULT 0,
                    failure_reason TEXT
                );
                CREATE TABLE IF NOT EXISTS lifecycle_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    job_id TEXT NOT NULL,
                    prev_state TEXT,
                    new_state TEXT NOT NULL,
                    event_utc TEXT NOT NULL,
                    detail TEXT
                );
                """
            )
            conn.commit()

    def reserve_job(self, job_id: str, model_id: str, job_dir: Path) -> float:
        if job_dir.exists():
            raise CorrectiveLedgerError(f"Exclusive job directory already exists: {job_dir}")
        t0 = time.monotonic()
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            if conn.execute("SELECT 1 FROM jobs WHERE state IN ('RESERVED', 'RUNNING')").fetchone():
                raise CorrectiveLedgerError("Unresolved diagnostic job blocks execution")
            if conn.execute("SELECT 1 FROM jobs WHERE job_id=?", (job_id,)).fetchone():
                raise CorrectiveLedgerError(f"Duplicate diagnostic job_id: {job_id}")
            cnt, used = conn.execute("SELECT COUNT(*), COALESCE(SUM(elapsed_sec), 0.0) FROM jobs").fetchone()
            if int(cnt) + 1 > self.max_jobs:
                raise CorrectiveLedgerError("Max 12 diagnostic jobs exceeded")
            rem_cum = self.cumulative_cap_sec - float(used)
            if rem_cum <= 1.0:
                raise CorrectiveLedgerError("Cumulative 3600s diagnostic budget exhausted")
            eff = min(self.job_cap_sec, rem_cum)
            job_dir.mkdir(parents=True, exist_ok=False)
            conn.execute(
                "INSERT INTO jobs (job_id, model_id, job_dir, state, job_budget_sec, started_monotonic) VALUES (?, ?, ?, 'RESERVED', ?, ?)",
                (job_id, model_id, str(job_dir), eff, t0),
            )
            conn.execute(
                "INSERT INTO lifecycle_events (job_id, prev_state, new_state, event_utc, detail) VALUES (?, NULL, 'RESERVED', ?, ?)",
                (job_id, now_utc, f"budget={eff:.2f}s"),
            )
            conn.commit()
        return eff

    def transition(self, job_id: str, new_state: str, *, elapsed_sec: Optional[float] = None, n_fits: int = 0, n_preds: int = 0, reason: Optional[str] = None) -> None:
        now_utc = dt.datetime.now(dt.timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute("BEGIN EXCLUSIVE")
            row = conn.execute("SELECT state, elapsed_sec FROM jobs WHERE job_id=?", (job_id,)).fetchone()
            if not row:
                raise CorrectiveLedgerError(f"Missing job_id: {job_id}")
            cur = row[0]
            if cur in {"COMPLETED", "FAILED", "BLOCKED", "INTERRUPTED"}:
                raise CorrectiveLedgerError(f"Terminal job state immutable: {cur} -> {new_state}")
            el = float(row[1]) if elapsed_sec is None else float(elapsed_sec)
            conn.execute(
                "UPDATE jobs SET state=?, elapsed_sec=?, n_fits=?, n_preds=?, failure_reason=? WHERE job_id=?",
                (new_state, el, int(n_fits), int(n_preds), reason, job_id),
            )
            conn.execute(
                "INSERT INTO lifecycle_events (job_id, prev_state, new_state, event_utc, detail) VALUES (?, ?, ?, ?, ?)",
                (job_id, cur, new_state, now_utc, reason),
            )
            conn.commit()

    def export_jobs_df(self) -> pd.DataFrame:
        with self._connect(readonly=True) as conn:
            return pd.read_sql_query("SELECT * FROM jobs ORDER BY id", conn)

    def export_events_df(self) -> pd.DataFrame:
        with self._connect(readonly=True) as conn:
            return pd.read_sql_query("SELECT * FROM lifecycle_events ORDER BY id", conn)
