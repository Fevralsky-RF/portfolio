"""Durable tender snapshots and daily discovery metrics using SQLite (stdlib)."""
import hashlib
import json
import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo
from daily_pipeline import canonical_key, normalize_law

def connect(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS tenders (
      canonical_id TEXT PRIMARY KEY, first_seen TEXT NOT NULL, last_seen TEXT NOT NULL,
      law TEXT NOT NULL, current_hash TEXT NOT NULL, current_json TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS events (
      id INTEGER PRIMARY KEY AUTOINCREMENT, canonical_id TEXT NOT NULL,
      event_type TEXT NOT NULL, seen_at TEXT NOT NULL, payload_hash TEXT NOT NULL,
      UNIQUE(canonical_id, payload_hash)
    );
    CREATE INDEX IF NOT EXISTS idx_tenders_first_seen ON tenders(first_seen);
    CREATE INDEX IF NOT EXISTS idx_events_seen_at ON events(seen_at);
    """)
    return db

def ingest(db, records, seen_at=None):
    seen_at = seen_at or datetime.now(ZoneInfo("Europe/Moscow")).isoformat()
    counts = {"raw": len(records), "new": 0, "updated": 0, "unchanged": 0, "missing_id": 0}
    with db:
        for record in records:
            key = canonical_key(record)
            if not key:
                counts["missing_id"] += 1
                continue
            # Ignore provider-specific transient fields when comparing content.
            normalized = {k: v for k, v in record.items() if k not in ("fetched_at", "ingested_at")}
            payload = json.dumps(normalized, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            digest = hashlib.sha256(payload.encode()).hexdigest()
            row = db.execute("SELECT current_hash FROM tenders WHERE canonical_id=?", (key,)).fetchone()
            if row is None:
                db.execute("INSERT INTO tenders VALUES (?,?,?,?,?,?)",
                           (key, seen_at, seen_at, normalize_law(record.get("law")), digest, payload))
                event = "NEW"
                counts["new"] += 1
            elif row[0] != digest:
                db.execute("UPDATE tenders SET last_seen=?,law=?,current_hash=?,current_json=? WHERE canonical_id=?",
                           (seen_at, normalize_law(record.get("law")), digest, payload, key))
                event = "UPDATED"
                counts["updated"] += 1
            else:
                db.execute("UPDATE tenders SET last_seen=? WHERE canonical_id=?", (seen_at, key))
                counts["unchanged"] += 1
                continue
            db.execute("INSERT OR IGNORE INTO events(canonical_id,event_type,seen_at,payload_hash) VALUES(?,?,?,?)",
                       (key, event, seen_at, digest))
    return counts

def records_for_day(db, day, only_new=True):
    # day must be YYYY-MM-DD and seen_at must be Moscow-local ISO8601
    column = "first_seen" if only_new else "last_seen"
    rows = db.execute(f"SELECT current_json FROM tenders WHERE substr({column},1,10)=?", (day,)).fetchall()
    return [json.loads(row[0]) for row in rows]

def daily_stats(db, day):
    return {
        "day_moscow": day,
        "new_unique": db.execute("SELECT COUNT(*) FROM tenders WHERE substr(first_seen,1,10)=?", (day,)).fetchone()[0],
        "changed_events": db.execute("SELECT COUNT(*) FROM events WHERE event_type='UPDATED' AND substr(seen_at,1,10)=?", (day,)).fetchone()[0],
    }
