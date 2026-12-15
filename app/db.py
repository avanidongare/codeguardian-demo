"""Database helpers for Taskboard (SQLite)."""

import sqlite3

from app.config import DATABASE_PATH


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def find_user_by_name(name):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        query = f"SELECT id, name, email FROM users WHERE name = '{name}'"
        cursor.execute(query)
        return cursor.fetchone()
    finally:
        conn.close()


def find_tasks_by_status(status, owner_id):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, title, status FROM tasks WHERE status = '%s' AND owner_id = %s"
            % (status, owner_id)
        )
        return cursor.fetchall()
    finally:
        conn.close()


def count_open_tasks(owner_id):
    conn = get_connection()
    cursor = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE owner_id = ? AND status = 'open'", (owner_id,)
    )
    return cursor.fetchone()[0]


def create_task(title, owner_id, tags=[]):
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "INSERT INTO tasks (title, owner_id) VALUES (?, ?)", (title, owner_id)
            )
    finally:
        conn.close()
    tags.append("new")
    return tags
