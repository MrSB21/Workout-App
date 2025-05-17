from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from ..db import get_db
from app.modules import renew_token, check_password, create_token, hash_password
from typing import Dict
import httpx
from pydantic import BaseModel
from app.models import Token
"""

This module defines the API routes for the authentication service using FastAPI.

Routes:
    - GET /example: Returns a simple message indicating the service is running.
"""

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str
    email: str
    name: str

USER_SERVICE_URL = 'http://user-service:8001/api/v1/user'

@router.post('/login')
async def handle_login(login_data: LoginRequest, db: Session = Depends(get_db)):
    # Get user data from user service
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{USER_SERVICE_URL}/users/{login_data.username}")
            
            if response.status_code == 404:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid username or password"
                )
            
            user_data = await response.json()
            stored_hashed_password = user_data.get("hashed_password")
            
            # Verify password
            if not check_password(login_data.password, stored_hashed_password):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid username or password"
                )
            
            # Create tokens
            tokens = create_token(user_id=user_data.get("id"))
            
            # Check if a token already exists for this user
            existing_token = db.query(Token).filter(Token.user_id == user_data.get("id")).first()
            
            if existing_token:
                # Update the existing token
                existing_token.refresh_token = tokens["refresh_token"]
            else:
                # Create a new token record
                refresh_token_record = Token(
                    user_id=user_data.get("id"),
                    refresh_token=tokens["refresh_token"],
                )
                db.add(refresh_token_record)
            
            db.commit()
            
            return {
                "access_token": tokens["access_token"],
                "refresh_token": tokens["refresh_token"],
                "token_type": "bearer"
            }
    
    except (httpx.RequestError, httpx.HTTPError) as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="User service unavailable"
        )

@router.post('/register')
async def handle_register(register_data: RegisterRequest, db: Session = Depends(get_db)):
    # Register user with user service
    try:
        async with httpx.AsyncClient() as client:
            # Check if username already exists
            check_response = await client.get(f"{USER_SERVICE_URL}/users/check/{register_data.username}")
            if check_response.status_code == 200 and (await check_response.json()).get("exists"):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already exists"
                )
            
            # Create new user
            user_data = {
                "username": register_data.username,
                "password": hash_password(register_data.password),
                "email": register_data.email,
                "name": register_data.name
            }
            
            create_response = await client.post(f"{USER_SERVICE_URL}/users/", json=user_data)
            
            if create_response.status_code != 201:
                status_code = int(create_response.status_code)
                raise HTTPException(
                    status_code=status_code,
                    detail="Failed to create user"
                )
            
            new_user = await create_response.json()
            
            # Create tokens for the new user
            tokens = create_token(user_id=new_user.get("id"))

            refresh_token_record = Token(
                user_id=new_user.get("id"),
                refresh_token=tokens["refresh_token"],
            )
            db.add(refresh_token_record)
            db.commit()
            
            return {
                "access_token": tokens["access_token"],
                "refresh_token": tokens["refresh_token"],
                "token_type": "bearer",
                "user_id": new_user.get("id")
            }
            
    except (httpx.RequestError, httpx.HTTPError) as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="User service unavailable"
        )

@router.post('/refresh')
async def handle_refresh_token(refresh_token: str = Body(..., embed=True), db: Session = Depends(get_db)):
    try:
        new_tokens = renew_token(refresh_token=refresh_token)
        
        return {
            "access_token": new_tokens["access_token"],
            "token_type": "bearer"
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )