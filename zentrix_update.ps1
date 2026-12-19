$ErrorActionPreference = "Stop"

Write-Host "Updating ZENTRIX AI..." -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path "app\prediction" | Out-Null
if (-not (Test-Path "app\prediction\__init__.py")) {
    Set-Content -Path "app\prediction\__init__.py" -Value '"""Trend analysis and risk estimation."""' -Encoding UTF8
}

@'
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


def get_incident(incident_id: int) -> dict | None:
    initialize_database()
    with _connect() as conn:
        row = conn.execute(
            "SELECT payload_json FROM incidents WHERE id = ?", (incident_id,)
        ).fetchone()
    return json.loads(row["payload_json"]) if row else None
'@ | Set-Content -Path "app\storage\database.py" -Encoding UTF8

@'
"""Explainable trend-based risk estimation using recent telemetry samples.

This is a heuristic trend indicator, not a trained machine-learning predictor.
"""
METRICS = ("cpu_percent", "memory_percent", "disk_percent")


def analyze_trend(samples: list[dict]) -> dict:
    if len(samples) < 3:
        return {
            "status": "insufficient_data",
            "samples_used": len(samples),
            "risk_level": "unknown",
            "message": "Collect at least 3 analysis samples to calculate a trend.",
            "metrics": {},
            "method": "Explainable first-to-last telemetry comparison",
        }

    recent = samples[-10:]
    results = {}
    warning_signals = []

    for metric in METRICS:
        first = float(recent[0].get(metric, 0.0))
        latest = float(recent[-1].get(metric, 0.0))
        change = round(latest - first, 2)

        if change >= 10:
            direction = "rising"
            warning_signals.append(metric)
        elif change <= -10:
            direction = "falling"
        else:
            direction = "stable"

        results[metric] = {
            "first_value": round(first, 2),
            "latest_value": round(latest, 2),
            "change_percentage_points": change,
            "direction": direction,
        }

    if len(warning_signals) >= 2:
        risk_level = "high"
    elif warning_signals:
        risk_level = "warning"
    else:
        risk_level = "low"

    return {
        "status": "available",
        "samples_used": len(recent),
        "risk_level": risk_level,
        "rising_metrics": warning_signals,
        "metrics": results,
        "message": (
            "Resource usage is increasing across recent samples."
            if warning_signals
            else "No strong increasing resource trend was found in recent samples."
        ),
        "method": "Explainable first-to-last telemetry comparison; not trained ML",
    }
'@ | Set-Content -Path "app\prediction\trend.py" -Encoding UTF8

@'
"""Explainable diagnosis using resource thresholds and telemetry trends."""


def diagnose(metrics: dict, detection: dict, trend: dict | None = None) -> dict:
    trend = trend or {}
    causes = []

    if metrics["cpu_percent"] >= 85:
        causes.append("CPU utilisation is high (>=85%).")
    if metrics["memory_percent"] >= 85:
        causes.append("Memory utilisation is high (>=85%).")
    if metrics["disk_percent"] >= 90:
        causes.append("Disk utilisation is high (>=90%).")

    rising = trend.get("rising_metrics", [])
    if rising:
        causes.append(
            "Recent telemetry shows increasing usage in: " + ", ".join(rising) + "."
        )

    if detection["is_anomaly"] and not causes:
        causes.append("The combined resource pattern differs from the initial reference baseline.")
    if not causes:
        causes.append("No high-resource threshold or strong increasing trend was detected.")

    if (
        metrics["cpu_percent"] >= 95
        or metrics["memory_percent"] >= 95
        or metrics["disk_percent"] >= 97
    ):
        severity = "critical"
    elif detection["is_anomaly"] or causes[0] != (
        "No high-resource threshold or strong increasing trend was detected."
    ) or trend.get("risk_level") == "high":
        severity = "warning"
    else:
        severity = "normal"

    return {
        "severity": severity,
        "probable_causes": causes,
        "evidence": {
            "cpu_percent": metrics["cpu_percent"],
            "memory_percent": metrics["memory_percent"],
            "disk_percent": metrics["disk_percent"],
            "anomaly_score": detection["anomaly_score"],
            "trend_risk": trend.get("risk_level", "unknown"),
        },
        "limitations": (
            "Diagnosis uses host-level metrics and recent sample trends. "
            "It does not yet inspect application logs, traces or service dependencies. "
            "Trend risk is heuristic and is not a trained failure prediction model."
        ),
    }
'@ | Set-Content -Path "app\diagnosis\engine.py" -Encoding UTF8

@'
"""Orchestrates monitoring, detection, trend analysis, diagnosis and planning."""
from app.monitoring.collector import collect_metrics
from app.detection.anomaly import AnomalyDetector
from app.diagnosis.engine import diagnose
from app.recovery.planner import plan_recovery
from app.prediction.trend import analyze_trend
from app.storage.database import (
    save_incident,
    save_telemetry,
    get_telemetry_history,
)

_detector = AnomalyDetector()


def analyze_current_system() -> dict:
    metrics = collect_metrics()
    save_telemetry(metrics)

    history = get_telemetry_history(limit=10)
    trend = analyze_trend(history)
    detection = _detector.predict(metrics)
    diagnosis = diagnose(metrics, detection, trend)
    recovery = plan_recovery(diagnosis)

    payload = {
        "timestamp": metrics["timestamp"],
        "metrics": metrics,
        "detection": detection,
        "trend": trend,
        "diagnosis": diagnosis,
        "recovery": recovery,
    }
    payload["incident_id"] = save_incident(payload)
    return payload
'@ | Set-Content -Path "app\services\analyzer.py" -Encoding UTF8

@'
"""ZENTRIX AI REST API."""
from fastapi import FastAPI, HTTPException, Query
from app.monitoring.collector import collect_metrics
from app.services.analyzer import analyze_current_system
from app.prediction.trend import analyze_trend
from app.storage.database import (
    initialize_database,
    list_incidents,
    get_incident,
    get_telemetry_history,
)

app = FastAPI(
    title="ZENTRIX AI",
    description=(
        "Software monitoring, anomaly detection, trend-based risk estimation, "
        "incident diagnosis and safe recovery planning."
    ),
    version="0.3.0",
)


@app.on_event("startup")
def startup():
    initialize_database()


@app.get("/")
def root():
    return {"project": "ZENTRIX AI", "status": "running", "version": app.version}


@app.get("/health")
def health():
    return {"status": "healthy", "service": "zentrix-api"}


@app.get("/metrics/current")
def current_metrics():
    return collect_metrics()


@app.get("/trends/current")
def current_trend():
    return analyze_trend(get_telemetry_history(limit=10))


@app.post("/incidents/analyze")
def analyze():
    return analyze_current_system()


@app.get("/incidents")
def incidents(limit: int = Query(default=25, ge=1, le=100)):
    return {"items": list_incidents(limit)}


@app.get("/incidents/{incident_id}")
def incident_detail(incident_id: int):
    payload = get_incident(incident_id)
    if payload is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return payload


@app.get("/recovery/verify/{incident_id}")
def verify_recovery(incident_id: int):
    """Compare current metrics with an incident snapshot; never performs recovery."""
    incident = get_incident(incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")

    before = incident["metrics"]
    current = collect_metrics()
    tracked = ("cpu_percent", "memory_percent", "disk_percent")
    changes = {
        key: round(float(current[key]) - float(before[key]), 2)
        for key in tracked
    }

    improved = [
        key for key in tracked
        if float(before[key]) >= 85 and float(current[key]) < float(before[key]) - 5
    ]
    still_high = [
        key for key in tracked
        if float(current[key]) >= (90 if key == "disk_percent" else 85)
    ]

    if improved and not still_high:
        status = "improved"
    elif still_high:
        status = "not_recovered"
    else:
        status = "inconclusive"

    return {
        "incident_id": incident_id,
        "verification_status": status,
        "before": {key: before[key] for key in tracked},
        "current": {key: current[key] for key in tracked},
        "change_percentage_points": changes,
        "improved_metrics": improved,
        "still_high_metrics": still_high,
        "note": (
            "This endpoint only compares metrics. It does not execute or confirm "
            "a restart or any other recovery action."
        ),
    }
'@ | Set-Content -Path "app\api\main.py" -Encoding UTF8

@'
"""Streamlit dashboard for the ZENTRIX AI API."""
import os
import requests
import streamlit as st

API_URL = os.getenv("ZENTRIX_API_URL", "http://127.0.0.1:8001")

st.set_page_config(page_title="ZENTRIX AI", page_icon="🛡️", layout="wide")
st.title("🛡️ ZENTRIX AI")
st.caption(
    "Live monitoring • Anomaly detection • Trend-based risk estimation • "
    "Incident diagnosis • Safe recovery planning"
)


def api_get(path):
    response = requests.get(f"{API_URL}{path}", timeout=8)
    response.raise_for_status()
    return response.json()


def api_post(path):
    response = requests.post(f"{API_URL}{path}", timeout=20)
    response.raise_for_status()
    return response.json()


try:
    health = api_get("/health")
    st.success(f"API status: {health['status']}")
except requests.RequestException:
    st.error(
        "Cannot connect to the API. Start it in another terminal with: "
        "python -m uvicorn app.api.main:app --host 127.0.0.1 --port 8001"
    )
    st.stop()

left, right = st.columns([1, 3])
with left:
    if st.button("🔄 Refresh dashboard", use_container_width=True):
        st.rerun()
    if st.button("🧠 Run system analysis", type="primary", use_container_width=True):
        try:
            st.session_state["latest_analysis"] = api_post("/incidents/analyze")
        except requests.RequestException as exc:
            st.error(f"Analysis request failed: {exc}")

try:
    metrics = api_get("/metrics/current")
    st.subheader("Current host metrics")
    c1, c2, c3 = st.columns(3)
    c1.metric("CPU", f"{metrics['cpu_percent']:.1f}%")
    c2.metric("Memory", f"{metrics['memory_percent']:.1f}%")
    c3.metric("Disk", f"{metrics['disk_percent']:.1f}%")
    st.caption(f"Snapshot: {metrics['timestamp']}")
except requests.RequestException as exc:
    st.warning(f"Metrics unavailable: {exc}")

analysis = st.session_state.get("latest_analysis")
if analysis:
    st.divider()
    st.subheader(f"Latest analysis · Incident #{analysis['incident_id']}")
    diagnosis = analysis["diagnosis"]
    st.metric("Incident severity", diagnosis["severity"].upper())

    st.write("**Probable causes**")
    for cause in diagnosis["probable_causes"]:
        st.write(f"- {cause}")

    st.write("**Anomaly detection**")
    st.json(analysis["detection"])

    st.write("**Recent trend analysis**")
    st.json(analysis["trend"])

    st.write("**Recovery plan (approval-gated dry run)**")
    st.info(analysis["recovery"]["recommended_action"])
    st.caption(analysis["recovery"]["safety_note"])
    st.caption(diagnosis["limitations"])

st.divider()
st.subheader("Recent telemetry trend")
try:
    trend = api_get("/trends/current")
    st.write(f"**Risk level:** {trend['risk_level'].upper()}")
    st.write(trend["message"])
    if trend.get("metrics"):
        trend_rows = [
            {"Metric": name, **values}
            for name, values in trend["metrics"].items()
        ]
        st.dataframe(trend_rows, use_container_width=True, hide_index=True)
    else:
        st.info("Run system analysis at least 3 times to build a trend.")
except requests.RequestException as exc:
    st.warning(f"Trend data unavailable: {exc}")

st.divider()
st.subheader("Recent incident history")
try:
    history = api_get("/incidents?limit=20")
    if history["items"]:
        st.dataframe(history["items"], use_container_width=True, hide_index=True)
    else:
        st.info("No incidents stored yet. Click 'Run system analysis'.")
except requests.RequestException as exc:
    st.warning(f"Incident history unavailable: {exc}")

st.caption(
    "Research prototype. Trend estimation is explainable heuristic analysis, "
    "not a trained ML failure predictor. Recovery actions are not executed."
)
'@ | Set-Content -Path "app\dashboard.py" -Encoding UTF8

Write-Host "ZENTRIX files updated." -ForegroundColor Green
Write-Host "Next: run the backend and test /health, /incidents/analyze and /trends/current."
