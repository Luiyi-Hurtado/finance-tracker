import sqlite3

from finance.database import connect_database


def test_connection_database(tmp_path):
    database_path = tmp_path / "test.db"
    conn = connect_database(database_path)

    try:
        foreign_keys = conn.execute("PRAGMA foreign_keys").fetchone()[0]

        assert database_path.exists()
        assert foreign_keys == 1
        assert conn.row_factory is sqlite3.Row

    finally:
        conn.close()
