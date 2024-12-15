from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_run_agent():
    payload = {"prompt": "Summarize this document"}
    response = client.post("/run-agent", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "output" in data
    assert "steps_taken" in data
    assert isinstance(data["steps_taken"], int)