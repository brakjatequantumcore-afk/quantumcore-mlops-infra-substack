from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_predict():
    response = client.post("/predict", json={"user_behavior": 0.7, "activity_time": 0.5})
    assert response.status_code == 200
    assert "prediction_score" in response.json()
