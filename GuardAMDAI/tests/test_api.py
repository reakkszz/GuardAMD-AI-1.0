from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_predict():
    response = client.post("/predict", json={
        "ph": 6.7,
        "tss": 8,
        "debit": 120,
        "fe": 0.5,
        "mn": 0.2,
        "rainfall": 200
    })
    assert response.status_code == 200
    assert "risk_level" in response.json()