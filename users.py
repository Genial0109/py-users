import sqlite3


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT)")
    return conn


def add_user(conn, name, email):
    """Add a user and return its id."""
    cur = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
    return cur.lastrowid


def find_user(conn, name):
    """The user's (id, name, email), found by name whatever its upper and lower case, or None."""
    return conn.execute("SELECT id, name, email FROM users WHERE LOWER(name) = LOWER(?)", (name,)).fetchone()
