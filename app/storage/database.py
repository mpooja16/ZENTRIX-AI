
"""SQLite persistence for ZENTRIX AI."""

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

        conn.execute("""
            CREATE TABLE IF NOT EXISTS healthy_telemetry_samples (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                metrics_json TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS detector_baseline (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                baseline_json TEXT NOT NULL,
                samples_used INTEGER NOT NULL,
                calibrated_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calibration_candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                metrics_json TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending'
            )
        """)

def save_telemetry(metrics: dict) -> int:
    initialize_database()

    with _connect() as conn:
        cursor = conn.execute(
            """INSERT INTO telemetry_samples(timestamp, metrics_json)
               VALUES (?, ?)""",
            (metrics["timestamp"], json.dumps(metrics)),
        )
        return int(cursor.lastrowid)


def get_telemetry_history(limit: int = 20) -> list[dict]:
    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            """SELECT metrics_json FROM telemetry_samples
               ORDER BY id DESC LIMIT ?""",
            (max(1, min(limit, 200)),),
        ).fetchall()

    return [
        json.loads(row["metrics_json"])
        for row in reversed(rows)
    ]


def save_healthy_telemetry(
    metrics: dict,
    operator_confirmed: bool = False,
) -> int:
    """Save a sample only after explicit operator confirmation."""

    if operator_confirmed is not True:
        raise PermissionError(
            "Operator confirmation is required to label telemetry healthy."
        )

    required = ("cpu_percent", "memory_percent", "disk_percent")

    for feature in required:
        if feature not in metrics:
            raise ValueError(f"Missing required metric: {feature}")

        value = float(metrics[feature])

        if not 0 <= value <= 100:
            raise ValueError(f"Invalid value for {feature}.")

    if not metrics.get("timestamp"):
        raise ValueError("Telemetry timestamp is required.")

    initialize_database()

    with _connect() as conn:
        cursor = conn.execute(
            """INSERT INTO healthy_telemetry_samples(timestamp, metrics_json)
               VALUES (?, ?)""",
            (metrics["timestamp"], json.dumps(metrics)),
        )
        return int(cursor.lastrowid)


def get_healthy_telemetry_samples(limit: int = 500) -> list[dict]:
    """Retrieve approved healthy telemetry samples."""

    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            """SELECT metrics_json FROM healthy_telemetry_samples
               ORDER BY id DESC LIMIT ?""",
            (max(1, min(limit, 5000)),),
        ).fetchall()

    return [
        json.loads(row["metrics_json"])
        for row in reversed(rows)
    ]


def save_calibration_candidate(metrics: dict) -> int:
    """Save eligible telemetry as a pending calibration candidate."""

    required = ("cpu_percent", "memory_percent", "disk_percent")

    for feature in required:
        if feature not in metrics:
            raise ValueError(f"Missing required metric: {feature}")

        value = float(metrics[feature])

        if not 0 <= value <= 100:
            raise ValueError(f"Invalid value for {feature}.")

    if not metrics.get("timestamp"):
        raise ValueError("Telemetry timestamp is required.")

    initialize_database()

    with _connect() as conn:
        cursor = conn.execute(
            """INSERT INTO calibration_candidates
               (timestamp, metrics_json, status)
               VALUES (?, ?, 'pending')""",
            (metrics["timestamp"], json.dumps(metrics)),
        )
        return int(cursor.lastrowid)


def get_calibration_candidates(
    status: str = "pending",
    limit: int = 100,
) -> list[dict]:
    """Retrieve calibration candidates by status."""

    if status not in ("pending", "approved", "rejected"):
        raise ValueError("Invalid candidate status.")

    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            """SELECT id, timestamp, metrics_json, status
               FROM calibration_candidates
               WHERE status = ?
               ORDER BY id DESC LIMIT ?""",
            (status, max(1, min(limit, 500))),
        ).fetchall()

    return [
        {
            "id": row["id"],
            "timestamp": row["timestamp"],
            "metrics": json.loads(row["metrics_json"]),
            "status": row["status"],
        }
        for row in rows
    ]


def update_calibration_candidate(candidate_id: int, status: str) -> bool:
    """Approve or reject a pending calibration candidate."""

    if status not in ("approved", "rejected"):
        raise ValueError("Status must be approved or rejected.")

    initialize_database()

    with _connect() as conn:
        candidate = conn.execute(
            """SELECT timestamp, metrics_json
               FROM calibration_candidates
               WHERE id = ? AND status = 'pending'""",
            (candidate_id,),
        ).fetchone()

        if candidate is None:
            return False

        if status == "approved":
            conn.execute(
                """INSERT INTO healthy_telemetry_samples
                   (timestamp, metrics_json)
                   VALUES (?, ?)""",
                (candidate["timestamp"], candidate["metrics_json"]),
            )

        cursor = conn.execute(
            """UPDATE calibration_candidates
               SET status = ?
               WHERE id = ? AND status = 'pending'""",
            (status, candidate_id),
        )

        return cursor.rowcount == 1


def save_detector_baseline(baseline: dict, samples_used: int):
    """Persist the calibrated detector baseline."""

    from datetime import datetime, timezone

    initialize_database()

    with _connect() as conn:
        conn.execute(
            """INSERT OR REPLACE INTO detector_baseline
               (id, baseline_json, samples_used, calibrated_at)
               VALUES (1, ?, ?, ?)""",
            (
                json.dumps(baseline),
                samples_used,
                datetime.now(timezone.utc).isoformat(),
            ),
        )


def get_detector_baseline() -> dict | None:
    """Retrieve the saved detector baseline."""

    initialize_database()

    with _connect() as conn:
        row = conn.execute(
            """SELECT baseline_json, samples_used, calibrated_at
               FROM detector_baseline WHERE id = 1"""
        ).fetchone()

    if row is None:
        return None

    return {
        "baseline": json.loads(row["baseline_json"]),
        "samples_used": row["samples_used"],
        "calibrated_at": row["calibrated_at"],
    }

def save_incident(payload: dict) -> int:
    """Save an analysed incident."""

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
    """List recent incidents."""

    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            """SELECT id, timestamp, severity, is_anomaly
               FROM incidents
               ORDER BY id DESC LIMIT ?""",
            (max(1, min(limit, 500)),),
        ).fetchall()

    return [dict(row) for row in rows]


def get_incident_history(limit: int = 50) -> list[dict]:
    """Retrieve recent incident payloads."""

    initialize_database()

    with _connect() as conn:
        rows = conn.execute(
            """SELECT payload_json FROM incidents
               ORDER BY id DESC LIMIT ?""",
            (max(1, min(limit, 500)),),
        ).fetchall()

    return [
        json.loads(row["payload_json"])
        for row in reversed(rows)
    ]


def get_incident(incident_id: int) -> dict | None:
    """Retrieve one incident by ID."""

    initialize_database()

    with _connect() as conn:
        row = conn.execute(
            """SELECT id, timestamp, severity, is_anomaly, payload_json
               FROM incidents WHERE id = ?""",
            (incident_id,),
        ).fetchone()

    if row is None:
        return None

    result = dict(row)
    result["payload"] = json.loads(result.pop("payload_json"))
    return result
