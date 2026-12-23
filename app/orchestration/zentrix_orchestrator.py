
"""Central multi-agent orchestration for ZENTRIX AI."""

from app.ai_agents.agents import (
    monitoring_agent,
    detection_agent,
    prediction_agent,
    diagnosis_agent,
    recovery_agent,
)


def run_multi_agent_analysis(
    metrics: dict,
    detection: dict,
    samples: list,
    log_analysis: dict | None = None,
) -> dict:

    log_analysis = log_analysis or {}

    # Shared workspace for inter-agent communication.
    shared_context = {}

    # Agent 1: Monitoring
    monitoring = monitoring_agent(metrics, samples)
    shared_context["monitoring"] = monitoring

    # Agent 2: Anomaly Detection
    detection_report = detection_agent(detection)
    shared_context["detection"] = detection_report

    # Agent 3: Prediction
    prediction = prediction_agent(samples)
    shared_context["prediction"] = prediction

    # Agent 4: Root Cause Analysis
    trend = prediction["trend_analysis"]

    diagnosis_report = diagnosis_agent(
        metrics,
        detection,
        trend,
        log_analysis,
    )
    shared_context["diagnosis"] = diagnosis_report

    # Agent 5: Recovery Planning
    recovery = recovery_agent(diagnosis_report["result"])
    shared_context["recovery"] = recovery

    return {
        "platform": "ZENTRIX AI",
        "architecture": "Collaborative Multi-Agent AI",
        "agent_count": 5,
        "status": "completed",
        "agents": shared_context,
        "communication": "Shared-context sequential agent coordination",
    }
