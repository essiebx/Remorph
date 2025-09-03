from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Remorph API"
    assert data["version"] == "0.1.0"
    assert "endpoints" in data
    assert "analyze" in data["endpoints"]
