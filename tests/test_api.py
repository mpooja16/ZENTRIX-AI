from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_metrics():
    response = client.get("/metrics/current")
    assert response.status_code == 200
    data = response.json()
    assert 0 <= data["cpu_percent"] <= 100
    assert 0 <= data["memory_percent"] <= 100

def test_analyze_and_history():
    response = client.post("/incidents/analyze")
    assert response.status_code == 200
    data = response.json()
    assert data["recovery"]["executed"] is False
    history = client.get("/incidents")
    assert history.status_code == 200
    assert len(history.json()["items"]) >= 1
