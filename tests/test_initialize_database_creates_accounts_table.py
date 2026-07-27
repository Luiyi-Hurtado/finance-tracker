from finance.database import connect_database, initialize_database


def test_initialize_database_creates_accounts_table(tmp_path):
    database_path = tmp_path / "test.db"
    initialize_database(database_path)
    conn = connect_database(database_path)

    try:
        table = conn.execute(
            """
            SELECT name
            FROM sqlite_schema
            WHERE type = 'table' AND name = 'accounts'
            """
        ).fetchone()

        assert table is not None
        assert table["name"] == "accounts"
    finally:
        conn.close()
