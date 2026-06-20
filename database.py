"""
database.py
------------
Data Access Layer (the "Model" infrastructure in our MVC architecture).

Responsibilities:
    1. Open/close the SQLite connection.
    2. Initialize the schema (run database.sql) on first launch.
    3. Auto-create parking slots based on config.SLOT_CONFIG.
    4. Provide generic execute / fetch helper methods that every
       manager class (auth, parking, payment, report) builds on top of.

Why a wrapper class instead of raw sqlite3 calls everywhere?
    - Centralizes error handling (no repeated try/except in every file).
    - Makes it trivial to switch to another DB engine later (e.g. MySQL)
      because only this file would need to change.
    - Ensures foreign keys & row factory are configured consistently.
"""

import sqlite3
import os
from config import DB_PATH, SCHEMA_PATH, SLOT_CONFIG


class Database:
    """Thin wrapper around sqlite3 that the rest of the app depends on."""

    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        # check_same_thread=False allows the connection to be safely used
        # from Tkinter callbacks (which all run on the main thread here).
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        # Return rows as dict-like objects so we can do row["column_name"]
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self._initialize_schema()
        self._seed_default_slots()

    # -------------------------------------------------------------
    # Setup helpers
    # -------------------------------------------------------------
    def _initialize_schema(self):
        """Runs database.sql to create tables if they do not exist yet."""
        if not os.path.exists(SCHEMA_PATH):
            raise FileNotFoundError(f"Schema file not found: {SCHEMA_PATH}")
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema_script = f.read()
        self.conn.executescript(schema_script)
        self.conn.commit()

    def _seed_default_slots(self):
        """
        Auto-creates parking slots on first run only.
        Slot numbers look like: 2W-01, 4W-01, HV-01 ...
        """
        prefixes = {"2-Wheeler": "2W", "4-Wheeler": "4W", "Heavy": "HV"}
        for vehicle_type, count in SLOT_CONFIG.items():
            existing = self.fetch_one(
                "SELECT COUNT(*) as cnt FROM parking_slots WHERE vehicle_type = ?",
                (vehicle_type,),
            )
            if existing["cnt"] > 0:
                continue  # already seeded, skip
            prefix = prefixes.get(vehicle_type, "GN")
            for i in range(1, count + 1):
                slot_number = f"{prefix}-{i:02d}"
                self.execute(
                    "INSERT INTO parking_slots (slot_number, floor, vehicle_type, status) "
                    "VALUES (?, ?, ?, 'FREE')",
                    (slot_number, 1, vehicle_type),
                )

    # -------------------------------------------------------------
    # Generic query helpers used throughout the app
    # -------------------------------------------------------------
    def execute(self, query: str, params: tuple = ()):
        """Run an INSERT/UPDATE/DELETE statement and commit immediately."""
        cursor = self.conn.cursor()
        try:
            cursor.execute(query, params)
            self.conn.commit()
            return cursor
        except sqlite3.Error as e:
            self.conn.rollback()
            raise RuntimeError(f"Database error: {e}") from e

    def fetch_one(self, query: str, params: tuple = ()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchone()

    def fetch_all(self, query: str, params: tuple = ()):
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()

    def close(self):
        if self.conn:
            self.conn.close()


# ---------------------------------------------------------------------
# Module-level singleton.
# Every other module does: `from database import db`
# This guarantees the whole application shares ONE connection/instance.
# ---------------------------------------------------------------------
db = Database()
