
import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from app.main import app
from app.models.user import UserModel
from app.api.routes import decode_jwt_token, SECRET_KEY, ALGORITHM
from app.db import get_db
from dotenv import load_dotenv
import jwt
client = TestClient(app)

def test_decode_jwt_token_valid():
    token = jwt.encode({"sub": "123"}, SECRET_KEY, algorithm=ALGORITHM)
    user_id = decode_jwt_token(token)
    assert user_id == "123"

def test_decode_jwt_token_invalid():
    with pytest.raises(Exception):
        decode_jwt_token("invalid.token.here")


def test_get_user_details(monkeypatch):
    def fake_decode(token): return "user123"
    monkeypatch.setattr("app.api.routes.decode_jwt_token", fake_decode)

    mock_user = UserModel(id="user123", username="test", hashed_password="xyz", email="test@test.com", name="Test")
    mock_query = MagicMock()
    mock_query.filter.return_value.first.return_value = mock_user

    def fake_get_db(): yield MagicMock(query=lambda _: mock_query)
    app.dependency_overrides[get_db] = fake_get_db

    response = client.get("/users/details", headers={"Authorization": "Bearer fake_token"})
    assert response.status_code == 200
    assert response.json()["username"] == "test"


def test_check_user_exists(monkeypatch):
    mock_query = MagicMock()
    mock_query.filter.return_value.first.return_value = True  # Simulate user exists

    def fake_get_db(): yield MagicMock(query=lambda _: mock_query)
    app.dependency_overrides[get_db] = fake_get_db

    response = client.get("/users/check/testuser")
    assert response.status_code == 200
    assert response.json() == {"exists": True}


def test_get_user_found(monkeypatch):
    mock_user = UserModel(
        id="1",
        username="testuser",
        email="a@b.com",
        hashed_password="x",
        name="Test"
    )

    mock_query = MagicMock()
    mock_query.filter.return_value.first.return_value = mock_user

    mock_db = MagicMock()
    mock_db.query = lambda _: mock_query

    app.dependency_overrides[get_db] = lambda: mock_db

    response = client.get("/users/testuser")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"



def test_create_user_success(monkeypatch):
    mock_db = MagicMock()
    mock_db.query.return_value.filter.return_value.first.return_value = None

    mock_db.add = lambda x: None
    mock_db.commit = lambda: None
    mock_db.refresh = lambda x: None

    app.dependency_overrides[get_db] = lambda: mock_db 



    response = client.post("/users/", json={
        "username": "newuser",
        "password": "hashedpass",
        "email": "new@example.com",
        "name": "New User"
    })
    assert response.status_code == 201
    assert response.json()["username"] == "newuser"
