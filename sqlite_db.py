import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "habits.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # returns dict-like rows
    return conn

def init_db():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL,
            ai_feedback TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_habit(name, description, date, ai_feedback):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO habits (name, description, date, ai_feedback)
        VALUES (?, ?, ?, ?)
    """, (name, description, date, ai_feedback))
    conn.commit()
    conn.close()


def get_all_habits():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM habits")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_habit_by_name(name):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM habits WHERE name = ?", (name,))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    return deleted > 0


def reset_habits():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM habits")
    conn.commit()
    conn.close()


def update_habit(old_name, new_name, new_description, new_date):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE habits
        SET name = ?, description = ?, date = ?
        WHERE name = ?
    """, (new_name, new_description, new_date, old_name))
    changed = cursor.rowcount
    conn.commit()
    conn.close()
    return changed > 0