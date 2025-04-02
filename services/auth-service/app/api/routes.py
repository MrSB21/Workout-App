from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from ..db import get_db
from app.modules import renew_token, check_password, create_token
from typing import Dict
import httpx
from pydantic import BaseModel
"""

This module defines the API routes for the authentication service using FastAPI.

Routes:
    - GET /example: Returns a simple message indicating the service is running.
"""

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str
    email: str
    name: str

@router.post('/login')
async def handle_login(login_data: LoginRequest, db: Session = Depends(get_db)):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"http://user-service:8000/users/{login_data.username}")
            if response.status_code == 404:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
            user_data = response.json()
            stored_hashed_password = user_data.get("hashed_password")
            if not check_password(login_data.password, stored_hashed_password):
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
            tokens = create_token(user_id=user_data.get("id"), username=login_data.username)
            return {
                "access_token": tokens["access_token"],
                "refresh_token": tokens["refresh_token"],
                "token_type": "bearer"
            }
    except httpx.RequestError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="User service unavailable")

@router.post('/register')
async def handle_register(register_data: RegisterRequest, db: Session = Depends(get_db)):
    try:
        async with httpx.AsyncClient() as client:
            check_response = await client.get(f"http://user-service:8000/users/check/{register_data.username}")
            if check_response.status_code == 200 and check_response.json().get("exists"):
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")
            user_data = {
                "username": register_data.username,
                "password": register_data.password,
                "email": register_data.email,
                "name": register_data.name
            }
            create_response = await client.post("http://user-service:8000/users/", json=user_data)
            if create_response.status_code != 201:
                raise HTTPException(status_code=create_response.status_code, detail="Failed to create user")
            new_user = create_response.json()
            tokens = create_token(user_id=new_user.get("id"), username=register_data.username)
            return {
                "access_token": tokens["access_token"],
                "refresh_token": tokens["refresh_token"],
                "token_type": "bearer",
                "user_id": new_user.get("id")
            }
    except httpx.RequestError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="User service unavailable")

@router.post('/refresh')
async def handle_refresh_token(refresh_token: str = Body(..., embed=True), db: Session = Depends(get_db)):
    try:
        new_tokens = renew_token(refresh_token=refresh_token)
        return {
            "access_token": new_tokens["access_token"],
            "token_type": "bearer"
        }
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
