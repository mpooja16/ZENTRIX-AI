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
