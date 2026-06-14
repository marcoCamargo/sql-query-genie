import os
import sqlite3
import argparse
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "ecommerce.db"
SCHEMA_PATH = Path(__file__).parent.parent / "database" / "schema.sql"
SEED_PATH = Path(__file__).parent.parent / "database" / "seed_data.sql"


class DatabaseManager:
    def __init__(self, db_path: str = None):
        self.db_path = str(db_path or DB_PATH)

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def inicializar(self):
        """Create tables and load seed data from SQL files."""
        with self._connect() as conn:
            for sql_file in (SCHEMA_PATH, SEED_PATH):
                if sql_file.exists():
                    conn.executescript(sql_file.read_text(encoding="utf-8"))
        print(f"Database initialized at {self.db_path}")

    def ejecutar_query(self, sql: str) -> tuple[pd.DataFrame | None, str | None]:
        """Execute a SQL query and return (DataFrame, None) or (None, error_message)."""
        try:
            with self._connect() as conn:
                df = pd.read_sql_query(sql, conn)
            return df, None
        except Exception as e:
            return None, str(e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--init", action="store_true", help="Initialize the database")
    args = parser.parse_args()
    if args.init:
        DatabaseManager().inicializar()
