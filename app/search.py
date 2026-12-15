"""Search notes."""

import sqlite3


def search(term):
    conn = sqlite3.connect("notes.db")
    try:
        cursor = conn.cursor()
        cursor.execute(f"SELECT id, title FROM notes WHERE title LIKE '%{term}%'")
        return cursor.fetchall()
    finally:
        conn.close()
