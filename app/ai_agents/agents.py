
"""ZENTRIX AI - Collaborative specialist agents."""

from datetime import datetime, timezone
from statistics import median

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

    recent = samples[-10:]
    metrics = ("cpu_percent", "memory_percent", "disk_percent")
    forecasts = {}

    timestamps = []

    for sample in recent:
        timestamp = sample.get("timestamp")

        if not timestamp:
            timestamps = []
            break

        try:
            parsed = datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )

            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)

            timestamps.append(parsed.timestamp())

        except (ValueError, TypeError, AttributeError):
            timestamps = []
            break

    time_aware = len(timestamps) == len(recent)

    if time_aware:
        intervals = [
            timestamps[i] - timestamps[i - 1]
            for i in range(1, len(timestamps))
        ]

        if any(interval <= 0 for interval in intervals):
            time_aware = False

    for metric in metrics:
        values = [
            float(sample.get(metric, 0))
            for sample in recent
        ]

        if len(values) < 3:
            continue

        if time_aware:
            intervals = [
                timestamps[i] - timestamps[i - 1]
                for i in range(1, len(timestamps))
            ]

            typical_interval = median(intervals)

            x_values = [
                timestamp - timestamps[0]
                for timestamp in timestamps
            ]

            x_mean = sum(x_values) / len(x_values)
            y_mean = sum(values) / len(values)

            denominator = sum(
                (x - x_mean) ** 2 for x in x_values
            )

            if denominator == 0:
                continue

            slope_per_second = sum(
                (x - x_mean) * (y - y_mean)
                for x, y in zip(x_values, values)
            ) / denominator

            change = slope_per_second * typical_interval

            predicted = values[-1] + (
                slope_per_second
                * typical_interval
                * forecast_steps
            )

            horizon_seconds = typical_interval * forecast_steps

        else:
            slope_per_sample = (
                values[-1] - values[0]
            ) / (len(values) - 1)

            change = slope_per_sample
            predicted = values[-1] + (
                slope_per_sample * forecast_steps
            )

            horizon_seconds = None

        predicted = max(0.0, min(100.0, predicted))

        forecasts[metric] = {
            "current_value": round(values[-1], 2),
            "predicted_value": round(predicted, 2),
            "change_per_sample": round(change, 2),
            "direction": (
    "rising" if round(predicted, 2) > round(values[-1], 2)
    else "falling" if round(predicted, 2) < round(values[-1], 2)
    else "stable"
),
            "forecast_steps": forecast_steps,
            "forecast_horizon_seconds": (
                round(horizon_seconds, 2)
                if horizon_seconds is not None
                else None
            ),
        }

    return {
        "agent": "Prediction Agent",
        "status": "completed",
        "forecasts": forecasts,
        "trend_analysis": trend,
        "method": "Short-horizon linear trend extrapolation; not trained ML",
        "limitation": (
            "Forecasts are short-horizon statistical estimates, "
            "not guaranteed failure predictions. Irregular or "
            "rapidly changing telemetry can reduce accuracy."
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
