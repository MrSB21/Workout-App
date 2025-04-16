"""
This module sets up the database connection and session management for the user service.

Attributes:
    DATABASE_URL (str): The database URL, fetched from environment variables or defaulting to a local PostgreSQL instance.
    engine (sqlalchemy.engine.base.Engine): The SQLAlchemy engine instance connected to the database.
    SessionLocal (sqlalchemy.orm.session.sessionmaker): A configured session factory for creating new database sessions.
    Base (sqlalchemy.ext.declarative.api.Base): The declarative base class for defining ORM models.
"""

import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)

# Check if running inside Docker
is_in_docker = os.getenv('DOCKER_RUN', '').lower() in ('true', '1', 't')

# Load .env in local dev
if not is_in_docker:
    load_dotenv()

# Use environment variables or defaults
DATABASE_URL = os.getenv(
    'DATABASE_URL',
    'postgresql://postgres:password@db:5432/userdb' if is_in_docker
    else f"postgresql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}@localhost:5432/{os.getenv('DB_NAME', 'userdb')}"
)

# Create the SQLAlchemy engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Yield a new database session for dependency injection."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
