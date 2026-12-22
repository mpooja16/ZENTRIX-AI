
"""Explainable infrastructure and application Root Cause Analysis."""

from app.diagnosis.correlation import correlate_evidence

METRICS = {
    "cpu_percent": {
        "label": "CPU utilisation",
        "warning": 85,
        "critical": 95,
    },
    "memory_percent": {
        "label": "Memory utilisation",
        "warning": 85,
        "critical": 95,
    },
    "disk_percent": {
        "label": "Disk utilisation",
        "warning": 90,
        "critical": 97,
    },
}


def diagnose(
    metrics: dict,
    detection: dict,
    trend: dict | None = None,
    log_analysis: dict | None = None,
) -> dict:

    trend = trend or {}
    log_analysis = log_analysis or {}

    correlation = correlate_evidence(
    metrics,
    trend,
    log_analysis,
    detection,
)

    deviations = detection.get("deviations", {})
    feature_status = detection.get("feature_status", {})
    rising = trend.get("rising_metrics", [])

    evidence = {}
    causes = []
    scores = {}

    # Infrastructure evidence.
    for key, config in METRICS.items():
        value = float(metrics.get(key, 0))
        deviation = float(deviations.get(key, 0))

        # Use detector classification when available.
        detector_status = feature_status.get(key, {}).get("status")

        if detector_status is not None:
            threshold_exceeded = detector_status in {
                "warning", "anomaly", "critical"
            }
            is_critical = detector_status == "critical"
        else:
            # Backward-compatible fallback.
            threshold_exceeded = value >= config["warning"]
            is_critical = value >= config["critical"]

        is_rising = key in rising

        # Negative deviations should not increase resource-risk scores.
        score = max(0.0, deviation)

        if threshold_exceeded:
            score += 2.0

        if is_rising:
            score += 1.0

        scores[key] = score

        evidence[key] = {
            "current_value": value,
            "anomaly_deviation": round(deviation, 3),
            "threshold_exceeded": threshold_exceeded,
            "critical": is_critical,
            "detector_status": detector_status or "legacy",
            "trend": "rising" if is_rising else "stable_or_falling",
            "contribution_score": round(score, 3),
        }

        if is_critical:
            causes.append(
                f"{config['label']} is critically high ({value:.1f}%)."
            )
        elif threshold_exceeded:
            causes.append(
                f"{config['label']} has been classified as abnormal "
                f"by the anomaly detector ({value:.1f}%)."
            )

        if is_rising:
            causes.append(
                f"{config['label']} is increasing in recent telemetry."
            )

    # Application log evidence.
    error_count = int(log_analysis.get("error_count", 0))
    warning_count = int(log_analysis.get("warning_count", 0))
    recurring_errors = log_analysis.get("recurring_errors", [])

    application_score = min(
        error_count + len(recurring_errors) * 2,
        20,
    )

    scores["application_logs"] = application_score

    if error_count:
        causes.append(
            f"Application logs contain {error_count} error event(s)."
        )

    if warning_count:
        causes.append(
            f"Application logs contain {warning_count} warning event(s)."
        )

    if recurring_errors:
        causes.append(
            f"{len(recurring_errors)} recurring application error pattern(s) detected."
        )

    # Evidence correlations.
    for item in correlation["correlations"]:
        causes.append(item["observation"])

    # Rank probable causes.
    primary_key = max(scores, key=scores.get)
    primary_score = scores[primary_key]
    total_score = sum(scores.values())

    if primary_score > 0:
        confidence = (primary_score / total_score) * 100

        if primary_key == "application_logs":
            primary_cause = "Application log errors"
            recommendation = (
                "Inspect recurring application errors, exception details "
                "and affected application components."
            )
        else:
            primary_cause = METRICS[primary_key]["label"]

            recommendations = {
                "cpu_percent": (
                    "Inspect CPU-intensive processes and review workload changes."
                ),
                "memory_percent": (
                    "Inspect memory-consuming processes and investigate possible memory leaks."
                ),
                "disk_percent": (
                    "Inspect disk usage and identify large or unnecessary files."
                ),
            }

            recommendation = recommendations[primary_key]
    else:
        primary_cause = "No significant cause identified"
        confidence = 0.0
        recommendation = "Continue monitoring and collect more evidence."

    # Determine incident severity.
    critical_found = (
        any(evidence[key]["critical"] for key in METRICS)
        or detection.get("severity") == "critical"
    )

    if critical_found or log_analysis.get("severity") == "critical":
        severity = "critical"
    elif (
        detection.get("is_anomaly")
        or causes
        or trend.get("risk_level") in ("warning", "high")
        or error_count > 0
    ):
        severity = "warning"
    else:
        severity = "normal"

    if not causes:
        causes.append(
            "No significant infrastructure or application issue was detected."
        )

    return {
        "severity": severity,
        "primary_cause": primary_cause,
        "confidence_score": round(confidence, 2),
        "probable_causes": causes,
        "contributing_factors": evidence,
        "application_log_evidence": {
            "error_count": error_count,
            "warning_count": warning_count,
            "recurring_errors": recurring_errors,
            "analysis_method": log_analysis.get(
                "method", "No application logs supplied."
            ),
        },
        "evidence_correlation": correlation,
        "evidence": {
            "cpu_percent": metrics.get("cpu_percent", 0),
            "memory_percent": metrics.get("memory_percent", 0),
            "disk_percent": metrics.get("disk_percent", 0),
            "anomaly_score": detection.get("anomaly_score", 0),
            "trend_risk": trend.get("risk_level", "unknown"),
        },
        "recovery_recommendation": recommendation,
        "limitations": (
            "Infrastructure and application causes are ranked using "
            "heuristic scores. Application log analysis uses keyword rules. "
            "Evidence correlation identifies co-occurring signals, not proven "
            "causality. Confidence is not a calibrated probability."
        ),
    }
