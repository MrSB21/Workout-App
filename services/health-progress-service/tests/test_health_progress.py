import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

sample_user = {
    "user_id": "test_user_123",
    "height": 180,
    "weight": 75
}

def test_create_health():
    response = client.post("/health", json=sample_user)
    assert response.status_code in [201, 400]  # 400 if already created

def test_get_health():
    response = client.get(f"/health/{sample_user['user_id']}")
    assert response.status_code == 200
    assert response.json()["user_id"] == sample_user["user_id"]

def test_update_health():
    update_data = {
        "user_id": "test_user_123",
        "height": 185,
        "weight": 80
    }
    response = client.put(f"/health/{update_data['user_id']}", json=update_data)
    assert response.status_code == 200
    assert round(response.json()["bmi"], 1) == round(update_data["weight"] / (update_data["height"] / 100) ** 2, 1)

def test_log_progress():
    progress_data = {
        "user_id": "test_user_123",
        "type": "weight",
        "value": 80,
        "unit": "kg"
    }
    response = client.post("/progress", json=progress_data)
    assert response.status_code == 201

def test_get_progress():
    response = client.get("/progress/test_user_123")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_bmi():
    response = client.get("/bmi/test_user_123")
    assert response.status_code == 200
    assert "bmi" in response.json()

def test_graph_data():
    response = client.get("/progress/graph-data/test_user_123?type=weight")
    assert response.status_code in [200, 404]  # 404 if no progress logged
