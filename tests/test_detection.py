
from app.detection.anomaly import AnomalyDetector


def test_detector_returns_valid_result():
    detector = AnomalyDetector()

    result = detector.predict({
        "cpu_percent": 22.0,
        "memory_percent": 43.0,
        "disk_percent": 42.0,
    })

    assert isinstance(result["is_anomaly"], bool)
    assert result["model"] == "DirectionalStatisticalAnomalyDetector"
    assert result["baseline_type"] == "initial_reference_values"
    assert "anomaly_score" in result
    assert "deviations" in result
    assert "critical_metrics" in result
