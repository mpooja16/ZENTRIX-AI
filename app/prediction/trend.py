
"""Explainable trend-based risk estimation for ZENTRIX AI."""

METRICS = ("cpu_percent", "memory_percent", "disk_percent")

WARNING_THRESHOLDS = {
    "cpu_percent": 75.0,
    "memory_percent": 80.0,
    "disk_percent": 80.0,
}

CRITICAL_THRESHOLDS = {
    "cpu_percent": 90.0,
    "memory_percent": 92.0,
    "disk_percent": 95.0,
}

RISING_THRESHOLD = 5.0


def analyze_trend(samples: list[dict]) -> dict:
    if len(samples) < 3:
        return {
            "status": "insufficient_data",
            "samples_used": len(samples),
            "risk_level": "unknown",
            "message": "Collect at least 3 analysis samples to calculate a trend.",
            "metrics": {},
            "method": "Explainable telemetry trend and threshold analysis",
        }

    recent = samples[-10:]

    results = {}
    rising_metrics = []
    warning_metrics = []
    critical_metrics = []

    for metric in METRICS:
        values = [float(sample.get(metric, 0.0)) for sample in recent]

        first = values[0]
        latest = values[-1]
        change = latest - first
        slope = change / max(len(values) - 1, 1)

        # Trend direction is independent of resource thresholds.
        if change >= RISING_THRESHOLD:
            direction = "rising"
            rising_metrics.append(metric)
        elif change <= -RISING_THRESHOLD:
            direction = "falling"
        else:
            direction = "stable"

        # Classify current utilisation using thresholds only.
        if latest >= CRITICAL_THRESHOLDS[metric]:
            threshold_status = "critical"
            critical_metrics.append(metric)
        elif latest >= WARNING_THRESHOLDS[metric]:
            threshold_status = "warning"
            warning_metrics.append(metric)
        else:
            threshold_status = "normal"

        results[metric] = {
            "first_value": round(first, 2),
            "latest_value": round(latest, 2),
            "change_percentage_points": round(change, 2),
            "average_change_per_sample": round(slope, 2),
            "direction": direction,
            "threshold_status": threshold_status,
        }

    # Risk is based on current threshold severity.
    # A rising trend is reported separately and cannot
    # independently turn normal utilisation into high risk.
    if critical_metrics or len(warning_metrics) >= 2:
        risk_level = "high"
    elif warning_metrics or rising_metrics:
        risk_level = "warning"
    else:
        risk_level = "low"

    if critical_metrics:
        message = "Critical resource utilisation detected."
    elif len(warning_metrics) >= 2:
        message = "Multiple resource threshold warnings detected."
    elif warning_metrics:
        message = "A resource has crossed its warning threshold."
    elif rising_metrics:
        message = "Resource utilisation is rising; continue monitoring."
    else:
        message = "No significant resource risk detected."

    return {
        "status": "available",
        "samples_used": len(recent),
        "risk_level": risk_level,
        "rising_metrics": rising_metrics,
        "warning_metrics": warning_metrics,
        "critical_metrics": critical_metrics,
        "metrics": results,
        "message": message,
        "method": (
            "Explainable telemetry trend and threshold analysis; "
            "not trained ML"
        ),
    }
