"""SQLite persistence for incidents and telemetry samples."""
import json
import sqlite3
from app.config import DB_PATH


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                severity TEXT NOT NULL,
                is_anomaly INTEGER NOT NULL,
                payload_json TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS telemetry_samples (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                metrics_json TEXT NOT NULL
            )
        """)


def save_telemetry(metrics: dict) -> int:
    initialize_database()
    with _connect() as conn:
        cursor = conn.execute(
            "INSERT INTO telemetry_samples(timestamp, metrics_json) VALUES (?, ?)",
            (metrics["timestamp"], json.dumps(metrics)),
        )
        return int(cursor.lastrowid)


def get_telemetry_history(limit: int = 20) -> list[dict]:
    initialize_database()
    with _connect() as conn:
        rows = conn.execute(
            "SELECT metrics_json FROM telemetry_samples ORDER BY id DESC LIMIT ?",
            (max(1, min(limit, 200)),),
        ).fetchall()
    # Return oldest-to-newest so trend calculations are chronological.
    return [json.loads(row["metrics_json"]) for row in reversed(rows)]


def save_incident(payload: dict) -> int:
    initialize_database()
    with _connect() as conn:
        cursor = conn.execute(
            """INSERT INTO incidents(timestamp, severity, is_anomaly, payload_json)
               VALUES (?, ?, ?, ?)""",
            (
                payload["timestamp"],
                payload["diagnosis"]["severity"],
                int(payload["detection"]["is_anomaly"]),
                json.dumps(payload),
            ),
        )
        return int(cursor.lastrowid)


def list_incidents(limit: int = 25) -> list[dict]:
    initialize_database()
    with _connect() as conn:
        rows = conn.execute(
            "SELECT id, timestamp, severity, is_anomaly FROM incidents "
            "ORDER BY id DESC LIMIT ?",
            (max(1, min(limit, 100)),),
        ).fetchall()
    return [dict(row) for row in rows]


def get_incident_history(limit: int = 50) -> list[dict]:
    """Retrieve historical incident payloads, newest first."""
    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            "SELECT id, payload_json FROM incidents "
            "ORDER BY id DESC LIMIT ?",
            (max(1, min(limit, 100)),),
        ).fetchall()

    history = []

    for row in rows:
        payload = json.loads(row["payload_json"])
        payload["incident_id"] = row["id"]
        history.append(payload)

    return history

def get_incident(incident_id: int) -> dict | None:
    initialize_database()
    with _connect() as conn:
        row = conn.execute(
            "SELECT payload_json FROM incidents WHERE id = ?", (incident_id,)
        ).fetchone()
    return json.loads(row["payload_json"]) if row else None
