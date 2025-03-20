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

# Correctly reference the Docker database service
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://postgres:password@db:5432/auth_db')

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


