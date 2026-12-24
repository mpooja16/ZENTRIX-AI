
import pytest

import app.detection.anomaly as anomaly_module
from app.detection.anomaly import AnomalyDetector


@pytest.fixture
def detector(monkeypatch):
    monkeypatch.setattr(
        anomaly_module, "get_detector_baseline", lambda: None
    )
    return AnomalyDetector()


def normal_metrics():
    return {
        "cpu_percent": 22.0,
        "memory_percent": 43.0,
        "disk_percent": 42.0,
    }


def test_detector_returns_valid_result(detector):
    result = detector.predict(normal_metrics())

    assert isinstance(result["is_anomaly"], bool)
    assert result["model"] == "DirectionalStatisticalAnomalyDetector"
    assert result["severity"] == "normal"
    assert result["baseline_type"] == "initial_reference_values"


def test_normal_telemetry(detector):
    result = detector.predict(normal_metrics())

    assert result["severity"] == "normal"
    assert result["is_anomaly"] is False
    assert result["critical_metrics"] == []


def test_warning_telemetry(detector):
    metrics = normal_metrics()
    metrics["memory_percent"] = 70.0

    result = detector.predict(metrics)

    assert result["severity"] == "warning"
    assert "memory_percent" in result["warning_metrics"]


@pytest.mark.parametrize(
    ("metric", "value"),
    [
        ("cpu_percent", 85.0),
        ("memory_percent", 85.0),
        ("disk_percent", 85.0),
    ],
)
def test_resource_anomalies(detector, metric, value):
    metrics = normal_metrics()
    metrics[metric] = value

    result = detector.predict(metrics)

    assert result["is_anomaly"] is True
    assert result["severity"] == "warning"
    assert metric in result["anomalous_metrics"]


@pytest.mark.parametrize(
    ("metric", "value"),
    [
        ("cpu_percent", 96.0),
        ("memory_percent", 96.0),
        ("disk_percent", 98.0),
    ],
)
def test_critical_resource_usage(detector, metric, value):
    metrics = normal_metrics()
    metrics[metric] = value

    result = detector.predict(metrics)

    assert result["severity"] == "critical"
    assert metric in result["critical_metrics"]


def test_missing_metric_is_rejected(detector):
    metrics = normal_metrics()
    del metrics["cpu_percent"]

    with pytest.raises(ValueError, match="Missing required metric"):
        detector.predict(metrics)


@pytest.mark.parametrize("value", [-1, 101])
def test_invalid_metric_range_is_rejected(detector, value):
    metrics = normal_metrics()
    metrics["cpu_percent"] = value

    with pytest.raises(ValueError, match="between 0 and 100"):
        detector.predict(metrics)


def test_healthy_telemetry_is_eligible_for_calibration(detector):
    healthy, result = detector.is_healthy_for_calibration(
        normal_metrics()
    )

    assert healthy is True
    assert result["severity"] == "normal"


def test_anomalous_telemetry_is_not_eligible_for_calibration(detector):
    metrics = normal_metrics()
    metrics["memory_percent"] = 90.0

    healthy, result = detector.is_healthy_for_calibration(metrics)

    assert healthy is False
    assert result["severity"] == "warning"


def test_calibration_requires_five_samples(detector):
    with pytest.raises(ValueError, match="At least 5"):
        detector.calibrate([normal_metrics()] * 4)


def test_calibration_with_five_healthy_samples(detector, monkeypatch):
    saved = {}

    def mock_save(baseline, samples_used):
        saved["baseline"] = baseline
        saved["samples_used"] = samples_used

    monkeypatch.setattr(
        anomaly_module, "save_detector_baseline", mock_save
    )

    samples = [
        {
            "cpu_percent": 20 + i,
            "memory_percent": 40 + i,
            "disk_percent": 30 + i,
        }
        for i in range(5)
    ]

    result = detector.calibrate(samples)

    assert result["status"] == "calibrated"
    assert result["samples_used"] == 5
    assert detector.calibrated is True
    assert saved["samples_used"] == 5
