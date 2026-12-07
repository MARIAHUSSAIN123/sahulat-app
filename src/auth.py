import hashlib
import hmac
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from src.logger import get_logger

DB_PATH = Path("database/sahulat.db")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
ITERATIONS = 200_000
log = get_logger("auth")


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return closing(sqlite3.connect(DB_PATH))


def init_users_table():
    """Creates the users table if it does not exist."""
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT (datetime('now', 'localtime'))
            )
        """)
        conn.commit()


def _hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS).hex()


def create_user(username, password):
    """Creates a new account. Returns (ok, message)."""
    username = (username or "").strip()
    if not USERNAME_RE.match(username):
        return False, "Username must be 3 to 20 characters: letters, numbers and underscore (_) only."
    if len(password or "") < 6:
        return False, "Password must be at least 6 characters."

    salt = os.urandom(16)
    try:
        with _connect() as conn:
            conn.execute(
                "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
                (username, salt.hex(), _hash_password(password, salt)),
            )
            conn.commit()
    except sqlite3.IntegrityError:
        return False, "This username already exists."

    log.info("New account created")
    return True, "Account created. Now log in from the Login tab."


def verify_user(username, password):
    """Checks the username and password. Returns True or False."""
    username = (username or "").strip()
    with _connect() as conn:
        row = conn.execute(
            "SELECT salt, password_hash FROM users WHERE username = ?", (username,)
        ).fetchone()

    if row is None:
        log.warning("Login failed: unknown user")
        return False

    salt = bytes.fromhex(row[0])
    ok = hmac.compare_digest(_hash_password(password or "", salt), row[1])
    if ok:
        log.info("Login successful")
    else:
        log.warning("Login failed: wrong password")
    return ok