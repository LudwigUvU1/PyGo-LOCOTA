from mimetypes import init
import sqlite3

DB_PATH = "../db.db"


def get_conection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conection()

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            middle_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            tag TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            experience INTEGER NOT NULL,
            levels_completed INTEGER NOT NULL
        );
    """)

    conn.commit()
    conn.close()
