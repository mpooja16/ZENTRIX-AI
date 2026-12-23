"""ZENTRIX AI REST API."""
from app.orchestration.zentrix_orchestrator import run_multi_agent_analysis

from fastapi import FastAPI, HTTPException, Query
from contextlib import asynccontextmanager
from pydantic import BaseModel

from app.monitoring.collector import collect_metrics
from app.services.analyzer import analyze_current_system, _detector
from app.prediction.trend import analyze_trend
from app.recovery.executor import restart_test_service

from app.storage.database import (
    initialize_database,
    list_incidents,
    get_incident,
    get_telemetry_history,
    save_healthy_telemetry,
    get_healthy_telemetry_samples,
    get_detector_baseline,
    save_calibration_candidate,
    get_calibration_candidates,
    update_calibration_candidate,
)


class HealthySampleApproval(BaseModel):
    operator_confirmed: bool

class CalibrationCandidateDecision(BaseModel):
    status: str
    operator_confirmed: bool

class TestServiceRecoveryApproval(BaseModel):
    operator_confirmed: bool

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield

app = FastAPI(
    lifespan=lifespan,
    title="ZENTRIX AI",
    description=(
        "Software monitoring, anomaly detection, trend-based risk estimation, "
        "incident diagnosis and safe recovery planning."
    ),
    version="0.3.0",
)


@app.get("/calibration/status")
def calibration_status():
    samples = get_healthy_telemetry_samples(limit=500)
    baseline = get_detector_baseline()

    return {
        "approved_samples": len(samples),
        "required_samples": 5,
        "calibrated": _detector.calibrated,
        "calibration_samples": _detector.calibration_samples,
        "baseline_saved": baseline is not None,
    }

@app.post("/calibration/candidates/{candidate_id}/decision")
def decide_calibration_candidate(
    candidate_id: int,
    decision: CalibrationCandidateDecision,
):
    if decision.operator_confirmed is not True:
        raise HTTPException(
            status_code=400,
            detail="Operator confirmation is required.",
        )

    if decision.status not in ("approved", "rejected"):
        raise HTTPException(
            status_code=400,
            detail="Status must be approved or rejected.",
        )

    updated = update_calibration_candidate(
        candidate_id,
        decision.status,
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Pending calibration candidate not found or already processed.",
        )

    return {
        "candidate_id": candidate_id,
        "status": decision.status,
        "message": f"Calibration candidate {decision.status} successfully.",
    }

@app.post("/calibration/collect")
def collect_calibration_candidate():
    metrics = collect_metrics()
    healthy, detection = _detector.is_healthy_for_calibration(metrics)

    if not healthy:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Telemetry is not eligible for calibration.",
                "severity": detection.get("severity"),
                "metrics": metrics,
                "anomalous_metrics": detection.get("anomalous_metrics"),
                "warning_metrics": detection.get("warning_metrics"),
                "critical_metrics": detection.get("critical_metrics"),
            },
        )

    candidate_id = save_calibration_candidate(metrics)

    return {
        "message": "Healthy telemetry saved as a pending candidate.",
        "candidate_id": candidate_id,
        "status": "pending",
        "metrics": metrics,
    }


@app.get("/calibration/candidates")
def list_calibration_candidates(status: str = "pending"):
    try:
        return {
            "candidates": get_calibration_candidates(status=status)
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
@app.post("/calibration/approve")
def approve_healthy_sample(approval: HealthySampleApproval):
    if approval.operator_confirmed is not True:
        raise HTTPException(
            status_code=400,
            detail="Operator confirmation is required.",
        )

    metrics = collect_metrics()
    healthy, detection = _detector.is_healthy_for_calibration(metrics)

    if not healthy:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Healthy sample approval rejected.",
                "reason": "System telemetry contains abnormal readings.",
                "severity": detection.get("severity"),
                "metrics": {
                    "cpu_percent": metrics.get("cpu_percent"),
                    "memory_percent": metrics.get("memory_percent"),
                    "disk_percent": metrics.get("disk_percent"),
                },
                "warning_metrics": detection.get("warning_metrics"),
                "critical_metrics": detection.get("critical_metrics"),
            },
        )

    saved = save_healthy_telemetry(
        metrics,
        operator_confirmed=True,
    )

    if not saved:
        raise HTTPException(
            status_code=400,
            detail="Healthy sample could not be saved.",
        )

    samples = get_healthy_telemetry_samples(limit=500)

    return {
        "message": "Healthy sample approved and saved.",
        "approved_samples": len(samples),
        "required_samples": 5,
    }

@app.post("/calibration/run")
def run_calibration():
    samples = get_healthy_telemetry_samples(limit=500)

    if len(samples) < 5:
        raise HTTPException(
            status_code=400,
            detail=f"Need at least 5 approved healthy samples. Current: {len(samples)}",
        )

    result = _detector.calibrate(samples)

    return {
        "message": "Detector calibration completed.",
        "calibration": result,
        "approved_samples": len(samples),
    }

@app.get("/")
def root():
    return {"project": "ZENTRIX AI", "status": "running", "version": app.version}


@app.get("/health")
def health():
    return {"status": "healthy", "service": "zentrix-api"}


@app.get("/metrics/current")
def current_metrics():
    return collect_metrics()

@app.get("/telemetry/history")
def telemetry_history(limit: int = Query(default=50, ge=1, le=200)):
    samples = get_telemetry_history(limit=limit)

    return {
        "status": "available",
        "count": len(samples),
        "samples": samples,
    }

@app.get("/trends/current")
def current_trend():
    return analyze_trend(get_telemetry_history(limit=10))


@app.post("/incidents/analyze")
def analyze():
    return analyze_current_system()

@app.post("/ai-agents/analyze")
def analyze_with_ai_agents():
    payload = analyze_current_system()

    samples = get_telemetry_history(limit=10)

    agent_result = run_multi_agent_analysis(
        metrics=payload["metrics"],
        detection=payload["detection"],
        samples=samples,
        log_analysis=payload["application_logs"]["analysis"],
    )

    payload["multi_agent_analysis"] = agent_result

    return payload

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

    before = incident.get("metrics") or incident.get("payload", {}).get("metrics")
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
@app.post("/recovery/execute-test-service")
def execute_test_service_recovery(
    approval: TestServiceRecoveryApproval,
):
    if approval.operator_confirmed is not True:
        raise HTTPException(
            status_code=400,
            detail="Explicit operator approval is required.",
        )

    result = restart_test_service(
        operator_confirmed=approval.operator_confirmed
    )

    if result["status"] == "target_not_found":
        raise HTTPException(status_code=404, detail=result)

    return result
