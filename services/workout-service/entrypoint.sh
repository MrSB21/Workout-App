#!/bin/bash
set -e

# Run migrations to ensure database schema is up to date
python -m app.db.migrations

# Seed the database
python -m app.seed.exercise

# Start the application
uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload