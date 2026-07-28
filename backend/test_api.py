from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_predict():
    response = client.post(
        "/predict",
        json={
            "text": "I love this movie"
        }
    )

    assert response.status_code == 200
    assert "prediction" in response.json()
    assert "confidence" in response.json()