import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parents[1] / "scamshield.db"

def connect():
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                content_type TEXT NOT NULL,
                content TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                reasons TEXT NOT NULL
            )
        """)

def save_scan(content_type, content, result):
    reasons = " | ".join(result["reasons"])
    with connect() as conn:
        conn.execute(
            "INSERT INTO scans (created_at, content_type, content, risk_score, risk_level, reasons) VALUES (?, ?, ?, ?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), content_type, content[:2000],
             result["risk_score"], result["risk_level"], reasons)
        )

def get_scans():
    with connect() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM scans ORDER BY scan_id DESC").fetchall()
        return [dict(row) for row in rows]

def clear_scans():
    with connect() as conn:
        conn.execute("DELETE FROM scans")
