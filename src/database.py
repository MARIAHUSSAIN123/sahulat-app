import sqlite3
from contextlib import closing
from pathlib import Path

from src.logger import get_logger

DB_PATH = Path("database/sahulat.db")
log = get_logger("database")


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return closing(sqlite3.connect(DB_PATH))


def init_db():
    """Table na ho to bana deta hai. App start par ek baar call karein."""
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT (datetime('now', 'localtime')),
                transaction_reference TEXT,
                method TEXT,
                amount_pkr REAL,
                predicted_label INTEGER,
                model_score REAL,
                threshold REAL,
                model_version TEXT
            )
        """)
        conn.commit()
    log.info("Database initialised at %s", DB_PATH)


def save_prediction(reference, method, amount, label, score, threshold, version):
    """Ek prediction save karta hai. Error ho to log karke dobara raise karta hai."""
    try:
        with _connect() as conn:
            cur = conn.execute(
                """INSERT INTO predictions
                   (transaction_reference, method, amount_pkr, predicted_label,
                    model_score, threshold, model_version)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (reference, method, amount, label, score, threshold, version),
            )
            conn.commit()
            record_id = cur.lastrowid
        log.info("Prediction saved record_id=%s label=%s", record_id, label)
        return record_id
    except sqlite3.Error as exc:
        log.error("Database save failed: %s", type(exc).__name__)
        raise


def fetch_history(limit=50):
    """Latest predictions return karta hai, newest pehle."""
    with _connect() as conn:
        cur = conn.execute(
            """SELECT record_id, created_at, transaction_reference, method,
                      amount_pkr, predicted_label, model_score, threshold
               FROM predictions ORDER BY record_id DESC LIMIT ?""",
            (limit,),
        )
        columns = [c[0] for c in cur.description]
        return [dict(zip(columns, row)) for row in cur.fetchall()]