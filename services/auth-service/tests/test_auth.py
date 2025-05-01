import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app
from app.modules import security


client = TestClient(app)

fake_user = {
    "id": "u123",
    "username": "suraj",
    "hashed_password": "$2b$12$something"  # dummy bcrypt hash
}


# 1. Successful Login
@patch("app.api.routes.httpx.AsyncClient.get")
@patch("app.api.routes.check_password", return_value=True)
@patch("app.api.routes.create_token")
@patch("app.api.routes.get_db")
def test_login_success(mock_db, mock_create_token, mock_check_password, mock_http_get):
    mock_http_get.return_value._aenter_.return_value.status_code = 200
    mock_http_get.return_value._aenter_.return_value.json.return_value = fake_user
    mock_create_token.return_value = {
        "access_token": "abc123",
        "refresh_token": "def456"
    }

    response = client.post("/login", json={"username": "suraj", "password": "password123"})
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert "refresh_token" in response.json()


# 2. Login - User Not Found
@patch("app.api.routes.httpx.AsyncClient.get")
def test_login_user_not_found(mock_http_get):
    mock_http_get.return_value._aenter_.return_value.status_code = 404
    response = client.post("/login", json={"username": "ghost", "password": "123"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


# 3. Login - Wrong Password
@patch("app.api.routes.httpx.AsyncClient.get")
@patch("app.api.routes.check_password", return_value=False)
def test_login_wrong_password(mock_check, mock_http_get):
    mock_http_get.return_value._aenter_.return_value.status_code = 200
    mock_http_get.return_value._aenter_.return_value.json.return_value = fake_user

    response = client.post("/login", json={"username": "suraj", "password": "wrongpass"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


# 4. Register - Successful
@patch("app.api.routes.httpx.AsyncClient.post")
@patch("app.api.routes.httpx.AsyncClient.get")
@patch("app.api.routes.create_token")
@patch("app.api.routes.get_db")
def test_register_success(mock_db, mock_create_token, mock_http_get, mock_http_post):
    mock_http_get.return_value._aenter_.return_value.status_code = 404
    mock_http_post.return_value._aenter_.return_value.status_code = 201
    mock_http_post.return_value._aenter_.return_value.json.return_value = {"id": "u123"}
    mock_create_token.return_value = {
        "access_token": "abc123",
        "refresh_token": "def456"
    }

    payload = {
        "username": "newuser",
        "password": "newpass123",
        "email": "new@example.com",
        "name": "New User"
    }

    response = client.post("/register", json=payload)
    assert response.status_code == 200
    assert "access_token" in response.json()


# 5. Register - Username Exists
@patch("app.api.routes.httpx.AsyncClient.get")
def test_register_username_exists(mock_http_get):
    mock_http_get.return_value._aenter_.return_value.status_code = 200
    mock_http_get.return_value._aenter_.return_value.json.return_value = {"exists": True}

    payload = {
        "username": "existinguser",
        "password": "pass",
        "email": "test@test.com",
        "name": "Test User"
    }

    response = client.post("/register", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "Username already exists"


# 6. Refresh Token - Success
@patch("app.api.routes.renew_token")
def test_refresh_success(mock_renew):
    mock_renew.return_value = {"access_token": "newtoken"}

    response = client.post("/refresh", json={"refresh_token": "validtoken"})
    assert response.status_code == 200
    assert response.json()["access_token"] == "newtoken"


# 7. Refresh Token - Expired
@patch("app.api.routes.renew_token", side_effect=ValueError("Refresh token is expired"))
def test_refresh_expired(mock_renew):
    response = client.post("/refresh", json={"refresh_token": "expired"})
    assert response.status_code == 401
    assert response.json()["detail"] == "Refresh token is expired"


# 8. Password Hash and Check Logic
def test_hash_and_check_password():
    raw = "test123"
    hashed = security.hash_password(raw)
    assert security.check_password(raw, hashed) == True
    assert security.check_password("wrong", hashed) == False


# 9. Token Creation
def test_create_token_contains_user_id():
    user_id = "user123"
    tokens = security.create_token(user_id)
    assert "access_token" in tokens
    assert "refresh_token" in tokens


# 10. Register - User Service Down
@patch("app.api.routes.httpx.AsyncClient.get", side_effect=Exception("connection error"))
def test_register_user_service_down(mock_http_get):
    payload = {
        "username": "test",
        "password": "pass",
        "email": "a@b.com",
        "name": "User"
    }

    response = client.post("/register", json=payload)
    assert response.status_code == 503
    assert response.json()["detail"] == "User service unavailable"