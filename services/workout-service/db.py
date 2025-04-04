"""
This module sets up the database connection and session management for the application.

Attributes:
    DATABASE_URL (str): The database URL, fetched from environment variables or defaulting to a local PostgreSQL instance.
    engine (sqlalchemy.engine.base.Engine): The SQLAlchemy engine instance connected to the database.
    SessionLocal (sqlalchemy.orm.session.sessionmaker): A configured session factory for creating new database sessions.
    Base (sqlalchemy.ext.declarative.api.Base): The declarative base class for defining ORM models.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

is_in_docker = os.getenv('DOCKER_RUN', '').lower() in ('true', '1', 't')

if not is_in_docker:
    logger.debug("Running outside Docker, loading .env file")
    load_dotenv()
else:
    logger.debug("Running in Docker environment")

# Correctly reference the Docker database service
DATABASE_URL = os.getenv('DATABASE_URL', 
    'postgresql://postgres:password@db:5432/workout_db' if is_in_docker 
    else f"postgresql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_SERVER')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

logger.debug(f"Database URL: {DATABASE_URL}")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    logger.debug("Database session created")
    try:
        yield db
    finally:
        logger.debug("Database session closed")
        db.close()