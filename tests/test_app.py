
import sys
import os

sys.path.insert(0, os.path.abspath(""))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict():
    sample_customer = {
        f"X{i}": 1000 for i in range(1, 24)
    }

    response = client.post("/predict", json=sample_customer)

    assert response.status_code == 200
    assert "result" in response.json()
    assert "default_probability" in response.json()
    assert "risk_band" in response.json()


def test_invalid_input():
    response = client.post("/predict", json={})
    assert response.status_code == 422
