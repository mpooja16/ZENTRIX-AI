
import pytest

from app.diagnosis.engine import diagnose
from app.diagnosis.correlation import correlate_evidence
from app.recovery.planner import plan_recovery


def normal_metrics():
    return {
        "cpu_percent": 25,
        "memory_percent": 45,
        "disk_percent": 40,
    }


def normal_detection():
    return {
        "is_anomaly": False,
        "severity": "normal",
        "anomaly_score": 0.2,
        "deviations": {},
        "feature_status": {},
    }


def test_normal_diagnosis():
    result = diagnose(normal_metrics(), normal_detection())

    assert result["severity"] == "normal"
    assert result["confidence_score"] == 0.0
    assert result["primary_cause"] == "No significant cause identified"


def test_high_cpu_is_flagged():
    metrics = normal_metrics()
    metrics["cpu_percent"] = 96

    detection = {
        **normal_detection(),
        "is_anomaly": True,
        "severity": "critical",
        "feature_status": {
            "cpu_percent": {"status": "critical"}
        },
    }

    result = diagnose(metrics, detection)

    assert result["severity"] == "critical"
    assert result["primary_cause"] == "CPU utilisation"
    assert any("CPU" in cause for cause in result["probable_causes"])


@pytest.mark.parametrize(
    ("metric", "primary_cause"),
    [
        ("cpu_percent", "CPU utilisation"),
        ("memory_percent", "Memory utilisation"),
        ("disk_percent", "Disk utilisation"),
    ],
)
def test_resource_probable_causes(metric, primary_cause):
    metrics = normal_metrics()
    metrics[metric] = 90

    detection = {
        **normal_detection(),
        "is_anomaly": True,
        "severity": "warning",
        "deviations": {metric: 3.0},
        "feature_status": {
            metric: {"status": "anomaly"}
        },
    }

    result = diagnose(metrics, detection)

    assert result["severity"] == "warning"
    assert result["primary_cause"] == primary_cause
    assert result["confidence_score"] > 0


def test_application_errors_are_identified():
    logs = {
        "error_count": 3,
        "warning_count": 1,
        "recurring_errors": ["Database connection failed"],
        "severity": "warning",
    }

    result = diagnose(normal_metrics(), normal_detection(), log_analysis=logs)

    assert result["severity"] == "warning"
    assert result["primary_cause"] == "Application log errors"
    assert result["application_log_evidence"]["error_count"] == 3


def test_critical_application_logs_raise_severity():
    logs = {"error_count": 1, "severity": "critical"}

    result = diagnose(normal_metrics(), normal_detection(), log_analysis=logs)

    assert result["severity"] == "critical"


def test_rising_resource_trend_is_detected():
    trend = {
        "rising_metrics": ["memory_percent"],
        "risk_level": "warning",
    }

    result = diagnose(normal_metrics(), normal_detection(), trend=trend)

    assert result["severity"] == "warning"
    assert result["contributing_factors"]["memory_percent"]["trend"] == "rising"


def test_memory_and_application_errors_are_correlated():
    metrics = normal_metrics()
    metrics["memory_percent"] = 90

    detection = {
        **normal_detection(),
        "feature_status": {
            "memory_percent": {"status": "anomaly"}
        },
    }

    logs = {"error_count": 2}

    result = correlate_evidence(metrics, {}, logs, detection)

    assert result["status"] == "correlations_found"
    assert result["correlation_count"] == 1
    assert result["correlations"][0]["relationship"] == "co_occurrence"


def test_no_correlation_for_healthy_system():
    result = correlate_evidence(
        normal_metrics(),
        {},
        {},
        normal_detection(),
    )

    assert result["status"] == "no_correlations"
    assert result["correlation_count"] == 0


def test_diagnosis_discloses_limitations():
    result = diagnose(normal_metrics(), normal_detection())

    assert "not proven" in result["limitations"]
    assert "not a calibrated probability" in result["limitations"]


def test_recovery_is_dry_run():
    result = plan_recovery({"severity": "critical"})

    assert result["mode"] == "DRY_RUN"
    assert result["executed"] is False
    assert result["approval_required"] is True


def test_memory_recovery_recommendation():
    result = plan_recovery({
        "severity": "warning",
        "primary_cause": "Memory utilisation",
        "contributing_factors": {
            "memory_percent": {
                "anomaly_deviation": 3.0,
                "threshold_exceeded": True,
                "critical": False,
                "trend": "stable_or_falling",
                "contribution_score": 5.0,
            }
        },
    })

    assert result["mode"] == "DRY_RUN"
    assert result["executed"] is False
    assert any(
        item["resource"] == "memory_percent"
        for item in result["action_plan"]
    )


def test_critical_cpu_recovery_requires_operator_approval():
    result = plan_recovery({
        "severity": "critical",
        "contributing_factors": {
            "cpu_percent": {
                "anomaly_deviation": 4.0,
                "threshold_exceeded": True,
                "critical": True,
                "trend": "rising",
                "contribution_score": 7.0,
            }
        },
    })

    assert result["approval_required"] is True
    assert result["executed"] is False
    assert result["action_plan"][0]["priority"] == "CRITICAL"


def test_application_log_recovery_action():
    result = plan_recovery({
        "severity": "warning",
        "primary_cause": "Application log errors",
    })

    assert result["action_plan"][0]["resource"] == "application_logs"
    assert result["action_plan"][0]["operator_approval_required"] is True
    assert result["executed"] is False


def test_normal_incident_has_no_recovery_action():
    result = plan_recovery({"severity": "normal"})

    assert result["action_plan"] == []
    assert result["approval_required"] is False
    assert result["executed"] is False
