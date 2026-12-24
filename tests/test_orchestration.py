
from app.ai_agents.agents import (
    monitoring_agent,
    detection_agent,
    prediction_agent,
    diagnosis_agent,
    recovery_agent,
)
from app.orchestration.zentrix_orchestrator import run_multi_agent_analysis


def sample_metrics():
    return {
        "cpu_percent": 30.0,
        "memory_percent": 45.0,
        "disk_percent": 40.0,
    }


def sample_detection():
    return {
        "is_anomaly": False,
        "severity": "normal",
        "anomaly_score": 0.2,
        "feature_status": {},
        "deviations": {},
    }


def sample_history():
    return [
        {
            "cpu_percent": 25 + i,
            "memory_percent": 40 + i,
            "disk_percent": 35 + i,
        }
        for i in range(5)
    ]


def test_monitoring_agent():
    result = monitoring_agent(sample_metrics(), sample_history())

    assert result["agent"] == "Monitoring Agent"
    assert result["status"] == "completed"
    assert result["samples_available"] == 5


def test_detection_agent():
    result = detection_agent(sample_detection())

    assert result["agent"] == "Anomaly Detection Agent"
    assert result["status"] == "completed"
    assert result["is_anomaly"] is False


def test_prediction_agent():
    result = prediction_agent(sample_history())

    assert result["agent"] == "Prediction Agent"
    assert result["status"] == "completed"
    assert "cpu_percent" in result["forecasts"]
    assert result["method"] == (
        "Short-horizon linear trend extrapolation; not trained ML"
    )


def test_prediction_agent_insufficient_data():
    result = prediction_agent(sample_history()[:2])

    assert result["status"] == "insufficient_data"
    assert result["forecasts"] == {}


def test_diagnosis_agent():
    result = diagnosis_agent(
        sample_metrics(),
        sample_detection(),
        {},
        {},
    )

    assert result["agent"] == "Root Cause Analysis Agent"
    assert result["status"] == "completed"
    assert result["result"]["severity"] == "normal"


def test_recovery_agent():
    result = recovery_agent({"severity": "critical"})

    assert result["agent"] == "Recovery Planning Agent"
    assert result["status"] == "completed"
    assert result["result"]["mode"] == "DRY_RUN"
    assert result["result"]["executed"] is False


def test_all_five_agents_execute():
    result = run_multi_agent_analysis(
        sample_metrics(),
        sample_detection(),
        sample_history(),
    )

    assert result["status"] == "completed"
    assert result["agent_count"] == 5

    expected_agents = [
        "monitoring",
        "detection",
        "prediction",
        "diagnosis",
        "recovery",
    ]

    assert list(result["agents"].keys()) == expected_agents


def test_agent_execution_results_are_completed():
    result = run_multi_agent_analysis(
        sample_metrics(),
        sample_detection(),
        sample_history(),
    )

    for name in (
        "monitoring",
        "detection",
        "prediction",
        "diagnosis",
        "recovery",
    ):
        assert result["agents"][name]["status"] == "completed"


def test_prediction_data_flows_into_diagnosis():
    result = run_multi_agent_analysis(
        sample_metrics(),
        sample_detection(),
        sample_history(),
    )

    prediction = result["agents"]["prediction"]["trend_analysis"]
    diagnosis = result["agents"]["diagnosis"]["result"]

    assert diagnosis["evidence"]["trend_risk"] == prediction["risk_level"]


def test_diagnosis_data_flows_into_recovery():
    result = run_multi_agent_analysis(
        sample_metrics(),
        sample_detection(),
        sample_history(),
    )

    diagnosis = result["agents"]["diagnosis"]["result"]
    recovery = result["agents"]["recovery"]["result"]

    assert recovery["primary_cause"] == diagnosis["primary_cause"]
    assert recovery["mode"] == "DRY_RUN"


def test_agent_output_discloses_forecast_limitations():
    result = prediction_agent(sample_history())

    assert "not guaranteed" in result["limitation"]


def test_orchestrator_uses_shared_context_sequentially():
    result = run_multi_agent_analysis(
        sample_metrics(),
        sample_detection(),
        sample_history(),
    )

    assert result["communication"] == (
        "Shared-context sequential agent coordination"
    )
    assert result["architecture"] == "Collaborative Multi-Agent AI"
