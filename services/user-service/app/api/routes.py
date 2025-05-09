from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from uuid import uuid4
import jwt

from app.db import get_db
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserOut

ALGORITHM = 'HS256'
SECRET_KEY = 'THISISANIMPORTANTKEYWESHOULDKEEPTHISSAF3'

router = APIRouter(prefix="/api/v1/user", tags=["user"])

def decode_jwt_token(token: str) -> str:
    """
    Decodes a JWT token and extracts the user ID.

    Args:
        token (str): The JWT token.

    Returns:
        str: The user ID extracted from the token.

    Raises:
        HTTPException: If the token is invalid or expired.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
        return user_id
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

# ===================================================
# IMPORTANT: Route Order Matters in FastAPI
# More specific routes must be defined before more generic ones
# Otherwise, path parameters will catch specific routes
# ===================================================

# -----------------------------
# Get user details for frontend
# -----------------------------
@router.get("/users/details", response_model=UserOut, response_model_exclude={"hashed_password"})
def get_user_details(
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    user_id: str = decode_jwt_token(token)
    print(f"Decoded user_id: {user_id}")
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User not found"
        )
    return user


# -----------------------------
# Check if username exists
# Used by Auth Service for registration
# -----------------------------
@router.get("/users/check/{username}")
def check_user_exists(username: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.username == username).first()
    return {"exists": bool(user)}


# -----------------------------
# Get user by username
# Used by Auth Service for login
# -----------------------------
@router.get("/users/{username}", response_model=UserOut)
def get_user(username: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.username == username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


# -----------------------------
# Create a new user
# Auth Service sends already hashed password
# -----------------------------
@router.post("/users/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    new_user = UserModel(
        id=str(uuid4()),
        username=user.username,
        hashed_password=user.password,  # password is already hashed!
        email=user.email,
        name=user.name
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# -----------------------------
# Debug endpoint to check if user exists by ID
# -----------------------------
@router.get("/debug/check_user/{user_id}")
def check_user_by_id(user_id: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if user:
        return {"exists": True, "user": UserOut.model_validate(user).model_dump()}
    return {"exists": False}


# -----------------------------
# Debug endpoint to list all users
# -----------------------------
@router.get("/debug/list_users")
def list_users(db: Session = Depends(get_db)):
    users = db.query(UserModel).all()
    return [UserOut.model_validate(user).model_dump() for user in users]


# -----------------------------
# Debug endpoint to decode JWT tokens
# -----------------------------
@router.get("/debug/decode_token")
def decode_token_debug(credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer())):
    token = credentials.credentials
    try:
        # Decode without verification to see the payload
        payload = jwt.decode(token, options={"verify_signature": False})
        return {
            "payload": payload,
            "header": jwt.get_unverified_header(token)
        }
    except Exception as e:
        return {"error": str(e)}
