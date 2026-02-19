"""
SQLite database utilities.

Basic helpers to get you started. You'll likely want to redesign the schema.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "output" / "cogs.db"


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(str(DB_PATH))


def init_db(conn: sqlite3.Connection):
    """Create initial tables. Modify this schema as needed."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            receipt_id TEXT PRIMARY KEY,
            supplier TEXT,
            date TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS line_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_id TEXT REFERENCES receipts(receipt_id),
            description TEXT,
            quantity REAL,
            unit TEXT,
            unit_price REAL,
            total REAL
        )
    """)
    conn.commit()
