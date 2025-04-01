from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from app.modules import renew_token, check_password, create_token
"""

This module defines the API routes for the authentication service using FastAPI.

Routes:
    - GET /example: Returns a simple message indicating the service is running.
"""

router = APIRouter()



# you can add your routes here

# @router.get('/example')
# async def example_route():
#     return {"messsage": "service is up running huh! that was easy"}


@router.post('login')
def handle_login(username: str, password: str, db: Session = Depends(get_db)):
    # get the data for username from the user service (hashed password)
    # user service can returns error and should handle it
    # using check_password to see if the password is the same
    # if check_password returns true you use create_token fn to create tokens
    # add tokens to the database
    # return access and refresh token to the client
    pass

@router.post('register')
def handle_register(username: str, password: str, db: Session = Depends(get_db)):
    pass

@router.post('refresh')
def handle_refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    try:
        new_access_token = renew_token(refresh_token=refresh_token)
        return new_access_token
    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )