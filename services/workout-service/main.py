"""
This module initializes and configures the FastAPI application for the workout service.

Functions:
    get_db: Dependency that provides a database session.
    root: Root endpoint that confirms the workout service is running.

Usage:
    - Ensure the database is set up and configured correctly.
    - Run this module to start the FastAPI application.
    - Access the root endpoint at '/' to verify the service is running.
"""
from fastapi import FastAPI
import logging
from app.api import api_router
from .db import SessionLocal, Base, engine

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Workout Service",
    description="API for managing user workouts and exercise routines",
    version="0.1.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Include API routes
app.include_router(api_router)

@app.get('/')
async def root():
    logger.debug("Root endpoint accessed")
    return {"message": "Workout service is running", "status": "OK"}

@app.get('/healthcheck')
async def healthcheck():
    logger.debug("Health check endpoint accessed")
    return {"status": "healthy"}