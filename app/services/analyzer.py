
"""Orchestrates monitoring, log analysis, detection, diagnosis and recovery."""

import logging

from app.monitoring.collector import collect_metrics
from app.detection.anomaly import AnomalyDetector
from app.diagnosis.engine import diagnose
from app.recovery.planner import plan_recovery
from app.prediction.trend import analyze_trend
from app.log_monitoring.collector import collect_logs
from app.log_monitoring.analyzer import analyze_logs
from app.config import DATA_DIR
from app.storage.database import (
    save_incident,
    save_telemetry,
    get_telemetry_history,
    get_incident_history,
)
from app.diagnosis.historical import compare_historical_incidents


_detector = AnomalyDetector()

# Configure application logging.
LOG_FILE = DATA_DIR / "logs" / "application.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("zentrix.application")
logger.setLevel(logging.INFO)
logger.propagate = False

if not any(
    getattr(handler, "baseFilename", None) == str(LOG_FILE.resolve())
    for handler in logger.handlers
):
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
    )
    logger.addHandler(file_handler)


def analyze_current_system() -> dict:
    logger.info("System analysis started.")

    # 1. Collect live host metrics.
    metrics = collect_metrics()
    save_telemetry(metrics)

    logger.info(
        "Telemetry collected: CPU=%.1f%%, Memory=%.1f%%, Disk=%.1f%%",
        metrics["cpu_percent"],
        metrics["memory_percent"],
        metrics["disk_percent"],
    )

    # 2. Collect and analyse application logs.
    log_collection = collect_logs(str(LOG_FILE))
    log_analysis = analyze_logs(log_collection.get("events", []))

    # 3. Analyse telemetry trends.
    history = get_telemetry_history(limit=10)
    trend = analyze_trend(history)

    # 4. Detect infrastructure anomalies.
    detection = _detector.predict(metrics)

    # 5. Combine infrastructure and application evidence.
    diagnosis = diagnose(
        metrics,
        detection,
        trend,
        log_analysis=log_analysis,
    )

    # 6. Compare with previous incidents.
    historical_incidents = get_incident_history(limit=50)

    current_snapshot = {
        "timestamp": metrics["timestamp"],
        "metrics": metrics,
        "diagnosis": diagnosis,
        "application_logs": {
            "analysis": log_analysis,
        },
    }

    historical_comparison = compare_historical_incidents(
        current_snapshot,
        historical_incidents,
    )

    # 7. Generate a safe recovery plan.
    recovery = plan_recovery(diagnosis)

    payload = {
        "timestamp": metrics["timestamp"],
        "metrics": metrics,
        "detection": detection,
        "trend": trend,
        "application_logs": {
            "file": str(LOG_FILE),
            "collection": log_collection,
            "analysis": log_analysis,
        },
        "diagnosis": diagnosis,
        "historical_comparison": historical_comparison,
        "recovery": recovery,
    }

    payload["incident_id"] = save_incident(payload)

    logger.info(
        "System analysis completed. Incident ID: %s",
        payload["incident_id"],
    )

    return payload
