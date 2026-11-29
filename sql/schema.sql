DROP TABLE IF EXISTS downtime_events;
DROP TABLE IF EXISTS reason_codes;

CREATE TABLE reason_codes (
    reason_code TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    description TEXT NOT NULL
);

CREATE TABLE downtime_events (
    log_id INTEGER PRIMARY KEY,
    machine_id TEXT NOT NULL,
    start_time TEXT NOT NULL,
    date TEXT NOT NULL,
    hour INTEGER NOT NULL CHECK (hour BETWEEN 0 AND 23),
    duration_min REAL NOT NULL CHECK (duration_min > 0),
    reason_code TEXT NOT NULL,
    FOREIGN KEY (reason_code) REFERENCES reason_codes(reason_code)
);
