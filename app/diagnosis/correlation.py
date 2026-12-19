
"""Evidence correlation engine for ZENTRIX AI.

Identifies co-occurring infrastructure and application signals.
Co-occurrence does not prove causality.
"""


def correlate_evidence(
    metrics: dict,
    trend: dict,
    log_analysis: dict,
) -> dict:

    correlations = []

    memory = float(metrics.get("memory_percent", 0))
    cpu = float(metrics.get("cpu_percent", 0))
    disk = float(metrics.get("disk_percent", 0))

    errors = int(log_analysis.get("error_count", 0))
    warnings = int(log_analysis.get("warning_count", 0))
    rising = trend.get("rising_metrics", [])

    if memory >= 85 and errors > 0:
        correlations.append({
            "signals": ["High memory utilisation", "Application errors"],
            "observation": (
                "High memory utilisation and application errors "
                "were observed in the same analysis."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect memory-consuming processes and database "
                "connection behaviour."
            ),
        })

    if cpu >= 85 and warnings > 0:
        correlations.append({
            "signals": ["High CPU utilisation", "Application warnings"],
            "observation": (
                "High CPU utilisation and application warnings "
                "were observed together."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect CPU-intensive processes and request latency."
            ),
        })

    if disk >= 90 and errors > 0:
        correlations.append({
            "signals": ["High disk utilisation", "Application errors"],
            "observation": (
                "High disk utilisation and application errors "
                "were observed together."
            ),
            "relationship": "co_occurrence",
            "investigation": (
                "Inspect available disk space and application "
                "write operations."
            ),
        })

    if rising and errors > 0:
        correlations.append({
            "signals": [
                "Increasing resource utilisation",
                "Application errors",
            ],
            "observation": (
                "Resource usage is increasing while application "
                "errors are present."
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
            "Rule-based cross-layer evidence correlation; "
            "co-occurrence does not establish causality."
        ),
    }
