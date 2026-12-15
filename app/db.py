"""Data access with parameterised queries only."""

import sqlite3
from contextlib import closing

DB_PATH = "notes.db"


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def find_note(note_id: int) -> tuple | None:
    with closing(get_connection()) as conn:
        cursor = conn.execute("SELECT id, title, body FROM notes WHERE id = ?", (note_id,))
        return cursor.fetchone()


def list_notes(owner: str) -> list[tuple]:
    with closing(get_connection()) as conn:
        cursor = conn.execute("SELECT id, title FROM notes WHERE owner = ?", (owner,))
        return cursor.fetchall()
