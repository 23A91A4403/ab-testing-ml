from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_predict_endpoint():
    response = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert response.status_code == 200

    data = response.json()
    assert "request_id" in data
    assert "model_variant" in data
    assert "prediction" in data
    assert "latency_ms" in data
