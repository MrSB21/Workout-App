import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock, MagicMock
import asyncio
import httpx
from sqlalchemy.orm import Session
from app.main import app
from app.models import Token
from app.db import get_db
from app.modules import security

# Create a mock Token for testing
@pytest.fixture
def mock_token():
    """Returns a mock Token that can be used for testing."""
    mock_token = MagicMock(spec=Token)
    mock_token.user_id = "u123"
    mock_token.refresh_token = "old_token"
    return mock_token

# Create a mock DB session for testing
@pytest.fixture
def mock_db_session(mock_token):
    """Returns a mock session that can be used for testing."""
    mock_session = MagicMock(spec=Session)
    
    # Create a mock query chain that can be used for different query patterns
    mock_query = MagicMock()
    mock_filter = MagicMock()
    mock_first = MagicMock()
    
    # Setup the query chain
    mock_session.query.return_value = mock_query
    mock_query.filter.return_value = mock_filter
    mock_filter.first.return_value = None  # Default to no existing token
    
    # Allow test to override this behavior when needed
    def set_token_exists(token=mock_token):
        mock_filter.first.return_value = token
    
    mock_session.set_token_exists = set_token_exists
    
    # Additional mock behaviors
    mock_session.commit.return_value = None
    mock_session.add.return_value = None
    
    return mock_session

# Override the get_db dependency
@pytest.fixture(autouse=True)
def override_get_db(mock_db_session):
    """Replace the get_db dependency with our mock session."""
    app.dependency_overrides[get_db] = lambda: mock_db_session
    yield
    app.dependency_overrides = {}

client = TestClient(app)

fake_user = {
    "id": "u123",
    "username": "suraj",
    "hashed_password": "$2b$12$something"  # dummy bcrypt hash
}

# 1. Successful Login
@patch("app.api.routes.create_token")
@patch("app.api.routes.check_password", return_value=True)
@patch("app.api.routes.httpx.AsyncClient")
def test_login_success(mock_httpx_client, mock_check_password, mock_create_token, mock_db_session, mock_token):
    # Set up the token to be found in the database
    mock_db_session.set_token_exists(mock_token)
    
    # Create a properly mocked async response
    mock_response = MagicMock()
    mock_response.status_code = 200
    # Make json method return the fake user when awaited
    mock_response.json = AsyncMock(return_value=fake_user)
    
    # Set up the client instance mock
    mock_client_instance = AsyncMock()
    mock_client_instance.get.return_value = mock_response
    mock_httpx_client.return_value.__aenter__.return_value = mock_client_instance

    mock_create_token.return_value = {
        "access_token": "abc123",
        "refresh_token": "def456"
    }

    response = client.post("/login", json={"username": "suraj", "password": "password123"})

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    mock_check_password.assert_called_once_with("password123", fake_user["hashed_password"])

# 2. Login - User Not Found
@patch("app.api.routes.httpx.AsyncClient")
def test_login_user_not_found(mock_httpx_client):
    mock_response = AsyncMock()
    mock_response.status_code = 404
    mock_httpx_client.return_value.__aenter__.return_value.get.return_value = mock_response

    response = client.post("/login", json={"username": "ghost", "password": "123"})
    assert response.status_code == 401
    assert "Invalid" in response.json()["detail"]

# 3. Login - Wrong Password
@patch("app.api.routes.httpx.AsyncClient")
@patch("app.api.routes.check_password", return_value=False)
def test_login_wrong_password(mock_check_password, mock_httpx_client):
    # Create a properly mocked async response
    mock_response = MagicMock()
    mock_response.status_code = 200
    # Make json method return the fake user when awaited
    mock_response.json = AsyncMock(return_value=fake_user)
    
    # Set up the client get response
    mock_httpx_client.return_value.__aenter__.return_value.get.return_value = mock_response

    response = client.post("/login", json={"username": "suraj", "password": "wrongpass"})
    assert response.status_code == 401
    assert "Invalid" in response.json()["detail"]
    mock_check_password.assert_called_once_with("wrongpass", fake_user["hashed_password"])

# 4. Register - Successful
@patch("app.api.routes.httpx.AsyncClient")
@patch("app.api.routes.create_token")
def test_register_success(mock_create_token, mock_httpx_client, mock_db_session):
    # Set up the check username response
    check_response = MagicMock()
    check_response.status_code = 404
    
    # Set up the check response json with direct return value
    check_response.json = AsyncMock(return_value={"exists": False})
    
    # Set up the create user response
    create_response = MagicMock()
    create_response.status_code = 201
    
    # Set up the create response json with direct return value
    create_response.json = AsyncMock(return_value={"id": "u123"})
    # Configure the client mock to return different responses for get vs post
    mock_client = AsyncMock()
    mock_client.get.return_value = check_response
    mock_client.post.return_value = create_response
    mock_httpx_client.return_value.__aenter__.return_value = mock_client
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
@patch("app.api.routes.httpx.AsyncClient")
def test_register_username_exists(mock_httpx_client):
    # Create a properly mocked response
    mock_response = MagicMock()
    mock_response.status_code = 200
    
    # Set up json with direct return value using AsyncMock
    mock_response.json = AsyncMock(return_value={"exists": True})
    
    # Set up the client mock
    mock_client = AsyncMock()
    mock_client.get.return_value = mock_response
    mock_httpx_client.return_value.__aenter__.return_value = mock_client

    payload = {
        "username": "existinguser",
        "password": "pass",
        "email": "test@test.com",
        "name": "Test User"
    }

    response = client.post("/register", json=payload)
    assert response.status_code == 400
    assert "Username already exists" in response.json()["detail"]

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
    assert "Refresh token is expired" in response.json()["detail"]

# 8. Password Hash and Check Logic
def test_hash_and_check_password():
    raw = "test123"
    hashed = security.hash_password(raw)
    assert security.check_password(raw, hashed) is True
    assert security.check_password("wrong", hashed) is False

# 9. Token Creation
def test_create_token_contains_user_id():
    user_id = "user123"
    tokens = security.create_token(user_id)
    assert "access_token" in tokens
    assert "refresh_token" in tokens

# 10. Register - User Service Down
@patch("app.api.routes.httpx.AsyncClient")
def test_register_user_service_down(mock_httpx_client):
    # Create a mock client that simulates a connection error
    mock_client = AsyncMock()
    
    # Instead of setting a side_effect on get, we'll have get() raise the exception directly
    async def mock_get_with_error(*args, **kwargs):
        raise httpx.RequestError("connection error", request=None)
    
    # Apply the mocked async function
    mock_client.get = mock_get_with_error
    mock_httpx_client.return_value.__aenter__.return_value = mock_client
    
    payload = {
        "username": "test",
        "password": "pass",
        "email": "a@b.com",
        "name": "User"
    }

    response = client.post("/register", json=payload)
    assert response.status_code == 503
    assert "User service unavailable" in response.json()["detail"]
