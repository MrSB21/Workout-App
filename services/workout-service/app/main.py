"""
This module initializes and configures the FastAPI application for the workout service.

Functions:
    root: Root endpoint that confirms the workout service is running.

Usage:
    - Ensure the database is set up and configured correctly.
    - Run this module to start the FastAPI application.
    - Access the root endpoint at '/' to verify the service is running.
"""
from fastapi import FastAPI
import logging
from app.db import Base, engine
from app.api import api_router
from sqlalchemy import text
import app.models  # Import all models to register them with SQLAlchemy
from fastapi.middleware.cors import CORSMiddleware

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Create the FastAPI app
app = FastAPI(
    title="Workout Service",
    description="API for managing user workouts and exercise routines",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add startup event AFTER app is defined
@app.on_event("startup")
async def startup_db_client():
    logger.debug("Testing database connection...")
    try:
        with engine.connect() as conn:
            # Use text() to create an executable SQL expression
            result = conn.execute(text("SELECT 1"))
            logger.debug(f"Database connection successful: {result.scalar()}")
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}")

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