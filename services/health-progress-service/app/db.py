import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv, find_dotenv

logging.basicConfig(level=logging.INFO)

# check if running inside docker
is_in_docker = os.getenv('DOCKER_RUN', '').lower() in ('true', '1', 't')

# load .env file only if not in docker
if not is_in_docker:
    load_dotenv(find_dotenv(), override=True)

# build db url based on env
DATABASE_URL = os.getenv(
    'DATABASE_URL',
    'postgresql://postgres:password@db:5432/healthdb' if is_in_docker
    else f"postgresql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}@localhost:5432/{os.getenv('DB_NAME', 'healthdb')}"
)

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# just log host and db name
try:
    logging.info(f"Connected to DB: {DATABASE_URL.split('@')[-1]}")
except Exception as e:
    logging.warning("Could not parse DB URL for logging.")
