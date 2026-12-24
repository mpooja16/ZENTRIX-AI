
import pytest

from app.prediction.trend import analyze_trend


def make_samples(cpu=30, memory=40, disk=35, count=5):
    return [
        {
            "cpu_percent": cpu,
            "memory_percent": memory,
            "disk_percent": disk,
        }
        for _ in range(count)
    ]


def test_insufficient_samples():
    result = analyze_trend(make_samples(count=2))

    assert result["status"] == "insufficient_data"
    assert result["risk_level"] == "unknown"
    assert result["samples_used"] == 2


def test_stable_telemetry_has_low_risk():
    result = analyze_trend(make_samples())

    assert result["status"] == "available"
    assert result["risk_level"] == "low"
    assert result["rising_metrics"] == []


def test_rising_resource_trend():
    samples = make_samples(count=5)

    for i, sample in enumerate(samples):
        sample["cpu_percent"] = 30 + (i * 6)

    result = analyze_trend(samples)

    assert result["risk_level"] == "warning"
    assert "cpu_percent" in result["rising_metrics"]
    assert result["metrics"]["cpu_percent"]["direction"] == "rising"


def test_falling_resource_trend():
    samples = make_samples(count=5)

    for i, sample in enumerate(samples):
        sample["memory_percent"] = 70 - (i * 6)

    result = analyze_trend(samples)

    assert result["metrics"]["memory_percent"]["direction"] == "falling"
    assert "memory_percent" not in result["rising_metrics"]


def test_cpu_warning_threshold():
    result = analyze_trend(make_samples(cpu=80))

    assert result["metrics"]["cpu_percent"]["threshold_status"] == "warning"
    assert result["risk_level"] == "warning"


def test_critical_memory_threshold():
    result = analyze_trend(make_samples(memory=95))

    assert result["metrics"]["memory_percent"]["threshold_status"] == "critical"
    assert "memory_percent" in result["critical_metrics"]
    assert result["risk_level"] == "high"


def test_multiple_warnings_produce_high_risk():
    result = analyze_trend(
        make_samples(cpu=80, memory=85)
    )

    assert len(result["warning_metrics"]) == 2
    assert result["risk_level"] == "high"


def test_disk_warning_threshold():
    result = analyze_trend(make_samples(disk=85))

    assert result["metrics"]["disk_percent"]["threshold_status"] == "warning"
    assert "disk_percent" in result["warning_metrics"]


def test_critical_cpu_threshold():
    result = analyze_trend(make_samples(cpu=95))

    assert result["risk_level"] == "high"
    assert "cpu_percent" in result["critical_metrics"]


def test_only_latest_ten_samples_are_used():
    samples = make_samples(cpu=20, count=12)

    for sample in samples[-10:]:
        sample["cpu_percent"] = 40

    result = analyze_trend(samples)

    assert result["samples_used"] == 10


def test_trend_method_discloses_limitation():
    result = analyze_trend(make_samples())

    assert "not trained ML" in result["method"]


@pytest.mark.parametrize(
    ("metric", "value", "expected"),
    [
        ("cpu_percent", 90, "critical"),
        ("memory_percent", 92, "critical"),
        ("disk_percent", 95, "critical"),
    ],
)
def test_critical_thresholds(metric, value, expected):
    result = analyze_trend(make_samples(**{
        metric.replace("_percent", ""): value
    }))

    assert result["metrics"][metric]["threshold_status"] == expected
