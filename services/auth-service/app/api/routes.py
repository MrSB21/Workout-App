from fastapi import APIRouter
"""

This module defines the API routes for the authentication service using FastAPI.

Routes:
    - GET /example: Returns a simple message indicating the service is running.
"""

router = APIRouter()



# you can add your routes here

@router.get('/example')
async def example_route():
    return {"messsage": "service is up running huh! that was easy"}