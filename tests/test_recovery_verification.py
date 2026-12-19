
import pytest
from fastapi.testclient import TestClient

import app.api.main as api_module


client = TestClient(api_module.app)


@pytest.mark.parametrize(
    "before, current, expected",
    [
        # Original resource remains high
        (
            {"cpu_percent": 90, "memory_percent": 40, "disk_percent": 20},
            {"cpu_percent": 88, "memory_percent": 40, "disk_percent": 20},
            "not_recovered",
        ),

        # Original resource improves
        (
            {"cpu_percent": 90, "memory_percent": 40, "disk_percent": 20},
            {"cpu_percent": 80, "memory_percent": 40, "disk_percent": 20},
            "improved",
        ),

        # A new resource becomes high
        (
            {"cpu_percent": 40, "memory_percent": 70, "disk_percent": 20},
            {"cpu_percent": 40, "memory_percent": 90, "disk_percent": 20},
            "new_issue_detected",
        ),

        # Original resource improves, but another becomes high
        (
            {"cpu_percent": 90, "memory_percent": 70, "disk_percent": 20},
            {"cpu_percent": 80, "memory_percent": 90, "disk_percent": 20},
            "improved_with_new_issue",
        ),

        # No clear improvement
        (
            {"cpu_percent": 70, "memory_percent": 60, "disk_percent": 20},
            {"cpu_percent": 75, "memory_percent": 60, "disk_percent": 20},
            "inconclusive",
        ),
    ],
)
def test_recovery_verification_status(
    monkeypatch, before, current, expected
):
    incident = {"metrics": before}

    monkeypatch.setattr(
        api_module,
        "get_incident",
        lambda incident_id: incident,
    )

    monkeypatch.setattr(
        api_module,
        "collect_metrics",
        lambda: current,
    )

    response = client.get("/recovery/verify/999")

    assert response.status_code == 200

    result = response.json()

    assert result["verification_status"] == expected


def test_recovery_verification_newly_high_resource(monkeypatch):
    before = {
        "cpu_percent": 40,
        "memory_percent": 70,
        "disk_percent": 20,
    }

    current = {
        "cpu_percent": 40,
        "memory_percent": 93,
        "disk_percent": 20,
    }

    monkeypatch.setattr(
        api_module,
        "get_incident",
        lambda incident_id: {"metrics": before},
    )

    monkeypatch.setattr(
        api_module,
        "collect_metrics",
        lambda: current,
    )

    response = client.get("/recovery/verify/999")

    result = response.json()

    assert result["newly_high_metrics"] == ["memory_percent"]
    assert result["verification_status"] == "new_issue_detected"
