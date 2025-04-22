#!/bin/bash
set -e

# Wait for the database to be ready
until pg_isready -h workout-db -U postgres; do
  echo "Waiting for workout-db..."
  sleep 2
done

# Run migrations to ensure database schema is up to date
python -m app.db.migrations

# Seed the database using Python
python -m app.seed

# Start the application
uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload