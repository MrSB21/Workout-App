from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from uuid import uuid4

from app.db import get_db
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserOut

router = APIRouter()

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
# Check if username exists
# Used by Auth Service for registration
# -----------------------------
@router.get("/users/check/{username}")
def check_user_exists(username: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.username == username).first()
    return {"exists": bool(user)}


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
# Get user details for frontend
# -----------------------------
@router.get("/users/details/{username}", response_model=UserOut, response_model_exclude={"hashed_password"})
def get_user_details(username: str, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.username == username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user
