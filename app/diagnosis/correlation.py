
"""Cross-layer evidence correlation for ZENTRIX AI.

Identifies co-occurring signals, not proven causality.
"""


def correlate_evidence(
    metrics: dict,
    trend: dict,
    log_analysis: dict,
    detection: dict | None = None,
) -> dict:

    detection = detection or {}

    feature_status = detection.get("feature_status", {})
    rising = trend.get("rising_metrics", [])

    correlations = []

    memory = float(metrics.get("memory_percent", 0))
    cpu = float(metrics.get("cpu_percent", 0))
    disk = float(metrics.get("disk_percent", 0))

    errors = int(log_analysis.get("error_count", 0))
    warnings = int(log_analysis.get("warning_count", 0))

    def abnormal(metric):
        status = feature_status.get(metric, {}).get("status")

        if status is not None:
            return status in {"warning", "anomaly", "critical"}

        # Backward-compatible fallback.
        thresholds = {
            "cpu_percent": 85,
            "memory_percent": 85,
            "disk_percent": 90,
        }
        return float(metrics.get(metric, 0)) >= thresholds[metric]

    if abnormal("memory_percent") and errors > 0:
        correlations.append({
            "signals": ["Abnormal memory utilisation", "Application errors"],
            "observation": (
                "Abnormal memory utilisation and application errors "
                "were observed in the same analysis."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect memory-consuming processes, possible memory leaks "
                "and database connection behaviour."
            ),
        })

    if abnormal("cpu_percent") and warnings > 0:
        correlations.append({
            "signals": ["Abnormal CPU utilisation", "Application warnings"],
            "observation": (
                "Abnormal CPU utilisation and application warnings "
                "were observed together."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect CPU-intensive processes and request latency."
            ),
        })

    if abnormal("disk_percent") and errors > 0:
        correlations.append({
            "signals": ["Abnormal disk utilisation", "Application errors"],
            "observation": (
                "Abnormal disk utilisation and application errors "
                "were observed together."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect available disk space and application write operations."
            ),
        })

    if rising and errors > 0:
        correlations.append({
            "signals": [
                "Increasing resource utilisation",
                "Application errors",
            ],
            "observation": (
                "Resource usage is increasing while application errors "
                "are present."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Compare recent telemetry and application error patterns."
            ),
        })

    return {
        "status": (
            "correlations_found" if correlations else "no_correlations"
        ),
        "correlation_count": len(correlations),
        "correlations": correlations,
        "method": (
            "Detector-informed rule-based cross-layer evidence correlation; "
            "co-occurrence does not establish causality."
        ),
    }
