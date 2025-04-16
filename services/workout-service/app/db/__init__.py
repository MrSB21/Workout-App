# Make this directory a Python package
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import logging

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Check if running in Docker
DOCKER_RUN = os.environ.get("DOCKER_RUN", "false").lower() == "true"
if DOCKER_RUN:
    logger.debug("Running in Docker environment")
    DATABASE_URL = os.environ.get("DATABASE_URL")
else:
    logger.debug("Running in local environment")
    DATABASE_URL = "sqlite:///./workout.db"

logger.debug(f"Database URL: {DATABASE_URL}")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()