from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
"""

This module initializes and configures the FastAPI application for the authentication service.

Functions:
    get_db: Dependency that provides a database session.
    root: Root endpoint that confirms the auth service is running.

Usage:
    - Ensure the database is set up and configured correctly.
    - Run this module to start the FastAPI application.
    - Access the root endpoint at '/' to verify the service is running.
"""
from app.api import api_router
from .db import SessionLocal, Base, engine

app = FastAPI()

# Add CORS middleware to allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

if __name__ == "_main_":
   
    Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get('/')
async def root():
    return "yay auth is running"