
"""ZENTRIX AI - Collaborative specialist agents."""

from app.diagnosis.engine import diagnose
from app.prediction.trend import analyze_trend
from app.recovery.planner import plan_recovery


def monitoring_agent(metrics: dict, samples: list) -> dict:
    return {
        "agent": "Monitoring Agent",
        "status": "completed",
        "metrics": metrics,
        "samples_available": len(samples),
    }


def detection_agent(detection: dict) -> dict:
    return {
        "agent": "Anomaly Detection Agent",
        "status": "completed",
        "severity": detection.get("severity", "unknown"),
        "is_anomaly": detection.get("is_anomaly", False),
        "anomaly_score": detection.get("anomaly_score", 0),
        "findings": detection.get("feature_status", {}),
    }


def prediction_agent(samples: list, forecast_steps: int = 3) -> dict:
    trend = analyze_trend(samples)

    if len(samples) < 3:
        return {
            "agent": "Prediction Agent",
            "status": "insufficient_data",
            "trend_analysis": trend,
            "forecasts": {},
            "method": "Linear trend extrapolation",
        }

    forecasts = {}
    metrics = ("cpu_percent", "memory_percent", "disk_percent")

    for metric in metrics:
        values = [
            float(sample.get(metric, 0))
            for sample in samples[-10:]
        ]

        if len(values) < 3:
            continue

        slope = (values[-1] - values[0]) / (len(values) - 1)
        latest = values[-1]
        predicted = max(0.0, min(100.0, latest + slope * forecast_steps))

        forecasts[metric] = {
            "current_value": round(latest, 2),
            "predicted_value": round(predicted, 2),
            "change_per_sample": round(slope, 2),
            "direction": (
                "rising" if slope > 0
                else "falling" if slope < 0
                else "stable"
            ),
            "forecast_steps": forecast_steps,
        }

    return {
        "agent": "Prediction Agent",
        "status": "completed",
        "forecasts": forecasts,
        "trend_analysis": trend,
        "method": "Short-horizon linear trend extrapolation; not trained ML",
        "limitation": (
            "Forecasts are sample-based estimates, not guaranteed "
            "failure predictions."
        ),
    }


def diagnosis_agent(
    metrics: dict,
    detection: dict,
    trend: dict,
    log_analysis: dict,
) -> dict:
    result = diagnose(
        metrics=metrics,
        detection=detection,
        trend=trend,
        log_analysis=log_analysis,
    )

    return {
        "agent": "Root Cause Analysis Agent",
        "status": "completed",
        "result": result,
    }


def recovery_agent(diagnosis: dict) -> dict:
    result = plan_recovery(diagnosis)

    return {
        "agent": "Recovery Planning Agent",
        "status": "completed",
        "result": result,
    }
