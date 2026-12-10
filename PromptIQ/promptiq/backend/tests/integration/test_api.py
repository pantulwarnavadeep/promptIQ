from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/api/v1/health").json() == {"status": "ok"}


def test_evaluate_endpoint():
    r = client.post("/api/v1/evaluate", json={"prompt": "Analyze this sales data and give insights."})
    assert r.status_code == 200
    body = r.json()
    assert body["policy"]["decision"] == "allow"
    assert body["intent"]["task"] == "data_analysis"
    assert body["prompt_quality"]["rubric_version"] == 1
