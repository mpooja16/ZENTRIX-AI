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

    thresholds = {
        "cpu_percent": 85,
        "memory_percent": 85,
        "disk_percent": 90,
    }

    changes = {
        key: round(float(current[key]) - float(before[key]), 2)
        for key in tracked
    }

    incident_resources = [
        key for key in tracked
        if float(before[key]) >= thresholds[key]
    ]

    improved = [
        key for key in incident_resources
        if float(current[key]) < float(before[key]) - 5
    ]

    still_high = [
        key for key in incident_resources
        if float(current[key]) >= thresholds[key]
    ]

    newly_high = [
        key for key in tracked
        if key not in incident_resources
        and float(current[key]) >= thresholds[key]
    ]

    if still_high:
        status = "not_recovered"
    elif newly_high and incident_resources and len(improved) == len(incident_resources):
        status = "improved_with_new_issue"
    elif newly_high:
        status = "new_issue_detected"
    elif incident_resources and len(improved) == len(incident_resources):
        status = "improved"
    else:
        status = "inconclusive"

    return {
        "incident_id": incident_id,
        "verification_status": status,
        "incident_resources": incident_resources,
        "improved_metrics": improved,
        "still_high_metrics": still_high,
        "newly_high_metrics": newly_high,
        "before": {key: before[key] for key in tracked},
        "current": {key: current[key] for key in tracked},
        "change_percentage_points": changes,
        "note": (
            "This is observational metric verification only. "
            "It does not execute or confirm any recovery action."
        ),
    }
