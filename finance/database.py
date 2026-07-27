import sqlite3
from pathlib import Path


def connect_database(database_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(database_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database(database_path: Path) -> None:
    conn = connect_database(database_path)

    try:
        with conn:
            conn.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        account_type TEXT NOT NULL
            CHECK (account_type IN ('checking', 'savings', 'cash')),
        currency TEXT NOT NULL DEFAULT 'EUR',
        opening_balance_cents INTEGER NOT NULL DEFAULT 0,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)""")
    finally:
        conn.close()
