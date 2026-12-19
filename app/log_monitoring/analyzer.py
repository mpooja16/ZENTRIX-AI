
"""Rule-based application log analysis for ZENTRIX AI."""

ERROR_KEYWORDS = (
    "error",
    "exception",
    "critical",
    "fatal",
    "traceback",
)

WARNING_KEYWORDS = (
    "warning",
    "warn",
    "timeout",
    "retry",
)


def analyze_logs(events: list[dict]) -> dict:
    """Classify log lines and identify recurring error messages."""

    errors = []
    warnings = []

    for event in events:
        message = event.get("message", "").strip()
        normalized = message.lower()

        if any(keyword in normalized for keyword in ERROR_KEYWORDS):
            errors.append(message)
        elif any(keyword in normalized for keyword in WARNING_KEYWORDS):
            warnings.append(message)

    error_count = len(errors)
    warning_count = len(warnings)

    if error_count >= 5:
        severity = "critical"
    elif error_count > 0:
        severity = "warning"
    elif warning_count > 0:
        severity = "info"
    else:
        severity = "normal"

    recurring = {}
    for message in errors:
        recurring[message] = recurring.get(message, 0) + 1

    recurring_errors = [
        {"message": message, "count": count}
        for message, count in recurring.items()
        if count >= 2
    ]

    return {
        "severity": severity,
        "total_events": len(events),
        "error_count": error_count,
        "warning_count": warning_count,
        "errors": errors,
        "warnings": warnings,
        "recurring_errors": recurring_errors,
        "method": "Keyword-based rule analysis; not an ML classifier.",
    }
