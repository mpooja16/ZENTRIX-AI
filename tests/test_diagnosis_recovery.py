from app.diagnosis.engine import diagnose
from app.recovery.planner import plan_recovery

def test_high_cpu_is_flagged():
    metrics = {"cpu_percent": 96, "memory_percent": 30, "disk_percent": 40}
    detection = {"is_anomaly": True, "anomaly_score": -0.2}
    result = diagnose(metrics, detection)
    assert result["severity"] == "critical"
    assert any("CPU" in cause for cause in result["probable_causes"])

def test_recovery_is_dry_run():
    result = plan_recovery({"severity": "critical"})
    assert result["mode"] == "DRY_RUN"
    assert result["executed"] is False
    assert result["approval_required"] is True
