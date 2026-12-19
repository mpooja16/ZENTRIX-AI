
"""Explainable, approval-gated recovery planner for ZENTRIX AI.

This module generates recommendations only.
It never executes operating-system commands.
"""

RESOURCE_ACTIONS = {
    "cpu_percent": {
        "action": "Inspect CPU-intensive processes and recent workload changes.",
        "reason": "CPU usage is elevated or showing an increasing trend.",
        "priority": "HIGH",
    },
    "memory_percent": {
        "action": "Inspect memory-consuming processes and investigate possible memory leaks.",
        "reason": "Memory usage is elevated or showing an abnormal deviation.",
        "priority": "HIGH",
    },
    "disk_percent": {
        "action": "Inspect disk usage, large files and unnecessary temporary data.",
        "reason": "Disk utilisation is elevated or showing an abnormal deviation.",
        "priority": "HIGH",
    },
}

ROOT_CAUSE_ACTIONS = {
    "Application log errors": {
        "action": "Inspect recurring application errors, exception details and affected application components.",
        "reason": "Application logs contain errors that require investigation.",
    },
}


def plan_recovery(diagnosis: dict) -> dict:
    severity = diagnosis.get("severity", "normal")
    primary_cause = diagnosis.get("primary_cause", "Not identified")
    factors = diagnosis.get("contributing_factors", {})

    action_plan = []

    # Primary root-cause recommendation.
    root_action = ROOT_CAUSE_ACTIONS.get(primary_cause)

    if root_action and severity in {"warning", "critical"}:
        action_plan.append({
            "resource": "application_logs",
            "recommended_action": root_action["action"],
            "reason": root_action["reason"],
            "priority": "CRITICAL" if severity == "critical" else "HIGH",
            "operator_approval_required": True,
            "executed": False,
        })

    # Secondary resource-related recommendations.
    if severity in {"warning", "critical"}:
        for metric, data in factors.items():
            if metric not in RESOURCE_ACTIONS:
                continue

            deviation = float(data.get("anomaly_deviation", 0))
            threshold_exceeded = data.get("threshold_exceeded", False)
            critical = data.get("critical", False)
            rising = data.get("trend") == "rising"

            if threshold_exceeded or critical or rising or deviation >= 2.5:
                resource = RESOURCE_ACTIONS[metric]

                action_plan.append({
                    "resource": metric,
                    "recommended_action": resource["action"],
                    "reason": resource["reason"],
                    "priority": "CRITICAL" if critical else resource["priority"],
                    "operator_approval_required": True,
                    "executed": False,
                })

    # Root-cause recommendation remains first.
    if root_action and action_plan:
        action_plan.sort(
            key=lambda item: item["resource"] != "application_logs"
        )
    else:
        action_plan.sort(
            key=lambda item: (
                float(factors.get(item["resource"], {}).get("contribution_score", 0)),
                item["priority"] == "CRITICAL",
            ),
            reverse=True,
        )

    if action_plan:
        recommended_action = action_plan[0]["recommended_action"]
    elif severity == "critical":
        recommended_action = "Escalate to an operator for immediate investigation."
    else:
        recommended_action = "No recovery action recommended."

    return {
        "mode": "DRY_RUN",
        "executed": False,
        "severity": severity,
        "primary_cause": primary_cause,
        "recommended_action": recommended_action,
        "action_plan": action_plan,
        "approval_required": bool(action_plan) or severity == "critical",
        "safety_note": (
            "Recommendations only. No process, service, container "
            "or machine setting was changed."
        ),
    }
