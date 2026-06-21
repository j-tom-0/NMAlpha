"""
Save-slot storage for NManager, backed by a local SQLite file.

Each save slot stores one full game state (the JSON-serialized dict produced
by state.serialize_for_json) under a user-chosen name. Saving to an existing
name overwrites it. There's no auto-save here on purpose -- the user explicitly
saves and loads, matching how the original CLI game had no persistence at all
and everything was manual/in-memory.
"""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

DB_PATH = Path(__file__).resolve().parent.parent / "nmanager_saves.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS saves (
            slot_name TEXT PRIMARY KEY,
            state_json TEXT NOT NULL,
            current_year INTEGER,
            current_race INTEGER,
            updated_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def save_game(slot_name: str, state_dict: dict, current_year: int, current_race: int):
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO saves (slot_name, state_json, current_year, current_race, updated_at)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(slot_name) DO UPDATE SET
            state_json=excluded.state_json,
            current_year=excluded.current_year,
            current_race=excluded.current_race,
            updated_at=excluded.updated_at
        """,
        (
            slot_name,
            json.dumps(state_dict),
            current_year,
            current_race,
            datetime.now(timezone.utc).isoformat(),
        ),
    )
    conn.commit()
    conn.close()


def load_game(slot_name: str) -> Optional[dict]:
    conn = get_connection()
    row = conn.execute(
        "SELECT state_json FROM saves WHERE slot_name = ?", (slot_name,)
    ).fetchone()
    conn.close()
    if row is None:
        return None
    return json.loads(row["state_json"])


def list_saves() -> list[dict]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT slot_name, current_year, current_race, updated_at FROM saves "
        "ORDER BY updated_at DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_save(slot_name: str) -> bool:
    conn = get_connection()
    cur = conn.execute("DELETE FROM saves WHERE slot_name = ?", (slot_name,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted
