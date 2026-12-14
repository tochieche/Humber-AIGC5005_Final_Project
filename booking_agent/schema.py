SCHEMA = """
CREATE TABLE IF NOT EXISTS reservations (
 id TEXT PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL,
 date TEXT NOT NULL, time TEXT NOT NULL, party INTEGER NOT NULL CHECK(party BETWEEN 1 AND 8),
 status TEXT NOT NULL CHECK(status IN ('confirmed','cancelled')),
 created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS slot_lookup ON reservations(date,time,status);
"""
