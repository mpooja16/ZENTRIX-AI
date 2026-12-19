
"""Historical incident comparison engine for ZENTRIX AI."""


def compare_historical_incidents(
    current_incident: dict,
    historical_incidents: list[dict],
) -> dict:
    """Compare current incident signals with previous incidents."""

    current_diagnosis = current_incident.get("diagnosis", {})
    current_metrics = current_incident.get("metrics", {})
    current_logs = current_incident.get("application_logs", {}).get(
        "analysis", {}
    )

    current_cause = current_diagnosis.get("primary_cause", "Unknown")

    current_errors = {
        item.get("message")
        for item in current_logs.get("recurring_errors", [])
        if item.get("message")
    }

    similar_incidents = []
    recurring_causes = {}
    recurring_errors = {}

    for incident in historical_incidents:
        if incident.get("incident_id") == current_incident.get("incident_id"):
            continue

        diagnosis = incident.get("diagnosis", {})
        logs = incident.get("application_logs", {}).get("analysis", {})

        cause = diagnosis.get("primary_cause", "Unknown")

        if cause != "Unknown":
            recurring_causes[cause] = recurring_causes.get(cause, 0) + 1

        historical_errors = {
            item.get("message")
            for item in logs.get("recurring_errors", [])
            if item.get("message")
        }

        common_errors = current_errors.intersection(historical_errors)

        for error in common_errors:
            recurring_errors[error] = recurring_errors.get(error, 0) + 1

        if cause == current_cause or common_errors:
            similar_incidents.append({
                "incident_id": incident.get("incident_id", "N/A"),
                "timestamp": incident.get("timestamp", "N/A"),
                "severity": diagnosis.get("severity", "Unknown"),
                "primary_cause": cause,
                "matching_errors": sorted(common_errors),
            })

    return {
        "status": "comparison_completed",
        "historical_incidents_analyzed": len(historical_incidents),
        "current_primary_cause": current_cause,
        "similar_incident_count": len(similar_incidents),
        "similar_incidents": similar_incidents,
        "recurring_causes": recurring_causes,
        "recurring_errors": recurring_errors,
        "method": (
            "Rule-based historical comparison using primary causes "
            "and recurring application error messages."
        ),
    }
