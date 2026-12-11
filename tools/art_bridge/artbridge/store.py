"""SQLite versionado: binarios direccionados por hash, revisiones de fotograma inmutables,
idempotencia, control de concurrencia optimista, cuotas y auditoría encadenada."""
import hashlib
import json
import os
import sqlite3
import time
from contextlib import contextmanager

SCHEMA_VERSION = 2

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS blobs(sha256 TEXT PRIMARY KEY, size INTEGER NOT NULL, data BLOB NOT NULL, created REAL NOT NULL);
CREATE TABLE IF NOT EXISTS jobs_v2(
  id TEXT PRIMARY KEY, actor TEXT NOT NULL, provider TEXT NOT NULL, prompt TEXT NOT NULL,
  status TEXT NOT NULL, version INTEGER NOT NULL DEFAULT 1, scale INTEGER, scale_source TEXT,
  atlas_sha TEXT REFERENCES blobs(sha256), candidate_sha TEXT REFERENCES blobs(sha256),
  lease_until REAL, created REAL NOT NULL, updated REAL NOT NULL);
CREATE TABLE IF NOT EXISTS frame_revisions(
  job TEXT NOT NULL REFERENCES jobs_v2(id), pose TEXT NOT NULL, revision INTEGER NOT NULL,
  source TEXT NOT NULL, crop TEXT, original_sha TEXT NOT NULL REFERENCES blobs(sha256),
  result_sha TEXT REFERENCES blobs(sha256), verdict TEXT NOT NULL,
  report_a TEXT NOT NULL, report_b TEXT NOT NULL, report_c TEXT NOT NULL, created REAL NOT NULL,
  PRIMARY KEY(job, pose, revision));
CREATE TABLE IF NOT EXISTS idempotency(key TEXT PRIMARY KEY, tool TEXT NOT NULL, request_sha TEXT NOT NULL, response TEXT NOT NULL, created REAL NOT NULL);
CREATE TABLE IF NOT EXISTS quota(provider TEXT NOT NULL, day TEXT NOT NULL, used INTEGER NOT NULL DEFAULT 0,
  halted INTEGER NOT NULL DEFAULT 0, halted_reason TEXT, PRIMARY KEY(provider, day));
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL NOT NULL, actor TEXT NOT NULL,
  tool TEXT NOT NULL, job TEXT, detail TEXT NOT NULL, prev_hash TEXT NOT NULL, hash TEXT NOT NULL);
CREATE TRIGGER IF NOT EXISTS blobs_inmutables_u BEFORE UPDATE ON blobs BEGIN SELECT RAISE(ABORT, 'blobs inmutables'); END;
CREATE TRIGGER IF NOT EXISTS blobs_inmutables_d BEFORE DELETE ON blobs BEGIN SELECT RAISE(ABORT, 'blobs inmutables'); END;
CREATE TRIGGER IF NOT EXISTS revisiones_inmutables_u BEFORE UPDATE ON frame_revisions BEGIN SELECT RAISE(ABORT, 'revisiones inmutables'); END;
CREATE TRIGGER IF NOT EXISTS revisiones_inmutables_d BEFORE DELETE ON frame_revisions BEGIN SELECT RAISE(ABORT, 'revisiones inmutables'); END;
CREATE TRIGGER IF NOT EXISTS auditoria_u BEFORE UPDATE ON audit BEGIN SELECT RAISE(ABORT, 'auditoría solo admite altas'); END;
CREATE TRIGGER IF NOT EXISTS auditoria_d BEFORE DELETE ON audit BEGIN SELECT RAISE(ABORT, 'auditoría solo admite altas'); END;
"""


class Conflict(RuntimeError):
    """Otro operador cambió el trabajo entre la lectura y la escritura."""


class IdempotencyMismatch(RuntimeError):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


class Store:
    def __init__(self, path):
        self.path = path
        if not os.path.exists(path):
            fd = os.open(path, os.O_CREAT | os.O_WRONLY, 0o600)
            os.close(fd)
        with self.connect() as db:
            self._migrate(db)

    @contextmanager
    def connect(self):
        conn = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA busy_timeout=30000")
        try:
            yield conn
        finally:
            conn.close()

    @contextmanager
    def tx(self):
        """Transacción de escritura serializada (BEGIN IMMEDIATE)."""
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                yield db
                db.execute("COMMIT")
            except BaseException:
                db.execute("ROLLBACK")
                raise

    def _migrate(self, db):
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("BEGIN IMMEDIATE")
        try:
            for stmt in [s for s in SCHEMA.split(";\n") if s.strip()]:
                db.execute(stmt)
            row = db.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()
            current = int(row[0]) if row else None
            legacy = db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='jobs'").fetchone()
            if current is None and legacy:
                self._migrate_v1(db)
            if current is not None and current > SCHEMA_VERSION:
                raise RuntimeError(f"Base de datos de una versión posterior ({current})")
            db.execute("INSERT OR IGNORE INTO meta VALUES('schema_version', ?)", (str(SCHEMA_VERSION),))
            db.execute("UPDATE meta SET value=? WHERE key='schema_version'", (str(SCHEMA_VERSION),))
            db.execute("COMMIT")
        except BaseException:
            db.execute("ROLLBACK")
            raise

    def _migrate_v1(self, db):
        """ART-BRIDGE-01 guardaba jobs/frames con INSERT OR REPLACE. Se conservan como legado sin validar."""
        now = time.time()
        for j in db.execute("SELECT * FROM jobs").fetchall():
            atlas = self.put_blob(db, j["atlas"]) if j["atlas"] else None
            cand = self.put_blob(db, j["candidate"]) if j["candidate"] else None
            db.execute("INSERT OR IGNORE INTO jobs_v2(id,actor,provider,prompt,status,version,atlas_sha,candidate_sha,created,updated) "
                       "VALUES(?,?,?,?,?,1,?,?,?,?)", (j["id"], j["actor"], j["provider"], j["prompt"], "legacy_" + j["status"], atlas, cand, now, now))
        for f in db.execute("SELECT * FROM frames").fetchall():
            o = self.put_blob(db, f["raw"])
            r = self.put_blob(db, f["sprite"]) if f["sprite"] else None
            db.execute("INSERT OR IGNORE INTO frame_revisions VALUES(?,?,1,?,NULL,?,?,'legacy_sin_validar','{}','{}','{}',?)",
                       (f["job"], f["pose"], f["source"], o, r, now))
        db.execute("ALTER TABLE jobs RENAME TO legacy_v1_jobs")
        db.execute("ALTER TABLE frames RENAME TO legacy_v1_frames")
        self.audit(db, "migracion", "migrate_v1", None, {"desde": 1, "hasta": SCHEMA_VERSION})

    # binarios
    @staticmethod
    def put_blob(db, data):
        h = sha(data)
        db.execute("INSERT OR IGNORE INTO blobs VALUES(?,?,?,?)", (h, len(data), data, time.time()))
        return h

    @staticmethod
    def blob(db, h):
        row = db.execute("SELECT data FROM blobs WHERE sha256=?", (h,)).fetchone()
        if row is None:
            raise KeyError(h)
        data = bytes(row[0])
        if sha(data) != h:
            raise RuntimeError(f"Integridad rota en blob {h}")
        return data

    # trabajos
    @staticmethod
    def job(db, ident):
        row = db.execute("SELECT * FROM jobs_v2 WHERE id=?", (ident,)).fetchone()
        if row is None:
            raise ValueError("Trabajo desconocido")
        return row

    @staticmethod
    def transition(db, ident, expected_version, **fields):
        fields["updated"] = time.time()
        cols = ",".join(f"{k}=?" for k in fields)
        cur = db.execute(f"UPDATE jobs_v2 SET {cols}, version=version+1 WHERE id=? AND version=?",
                         (*fields.values(), ident, expected_version))
        if cur.rowcount != 1:
            raise Conflict(f"El trabajo {ident} cambió mientras se procesaba (versión {expected_version})")
        return expected_version + 1

    @staticmethod
    def next_revision(db, job, pose):
        row = db.execute("SELECT COALESCE(MAX(revision),0) FROM frame_revisions WHERE job=? AND pose=?", (job, pose)).fetchone()
        return int(row[0]) + 1

    # idempotencia
    @staticmethod
    def idem_get(db, key, tool, request):
        if not key:
            return None
        row = db.execute("SELECT * FROM idempotency WHERE key=?", (key,)).fetchone()
        if row is None:
            return None
        if row["tool"] != tool or row["request_sha"] != sha(canonical(request).encode()):
            raise IdempotencyMismatch("La clave de idempotencia ya se usó con otra petición")
        return json.loads(row["response"])

    @staticmethod
    def idem_put(db, key, tool, request, response):
        if key:
            db.execute("INSERT INTO idempotency VALUES(?,?,?,?,?)", (key, tool, sha(canonical(request).encode()), canonical(response), time.time()))

    # auditoría encadenada
    @staticmethod
    def audit(db, actor, tool, job, detail):
        prev = db.execute("SELECT hash FROM audit ORDER BY id DESC LIMIT 1").fetchone()
        prev_hash = prev[0] if prev else "0" * 64
        ts = time.time()
        body = canonical({"ts": ts, "actor": actor, "tool": tool, "job": job, "detail": detail, "prev": prev_hash})
        h = sha(body.encode())
        db.execute("INSERT INTO audit(ts,actor,tool,job,detail,prev_hash,hash) VALUES(?,?,?,?,?,?,?)",
                   (ts, actor, tool, job, canonical(detail), prev_hash, h))
        return h

    def verify_audit(self):
        with self.connect() as db:
            prev = "0" * 64
            n = 0
            for r in db.execute("SELECT * FROM audit ORDER BY id"):
                body = canonical({"ts": r["ts"], "actor": r["actor"], "tool": r["tool"], "job": r["job"],
                                  "detail": json.loads(r["detail"]), "prev": prev})
                if r["prev_hash"] != prev or sha(body.encode()) != r["hash"]:
                    return {"ok": False, "roto_en": r["id"]}
                prev = r["hash"]
                n += 1
            return {"ok": True, "entradas": n, "ultimo": prev}
