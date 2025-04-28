#!/bin/sh
# filepath: /Users/psy/cs/js/deeproawt/workout-app/services/workout-service/entrypoint.sh

# Exit immediately if a command exits with a non-zero status.
set -e

# Database connection details (use environment variables if set, otherwise defaults)
DB_HOST=${POSTGRES_HOST:-workout-db}
DB_PORT=${POSTGRES_PORT:-5432}
DB_USER=${POSTGRES_USER:-postgres} # pg_isready needs a user, default 'postgres' often works
DB_NAME=${POSTGRES_DB:-workout_db} # Optional, but good practice

WAIT_TIMEOUT=30 # Seconds to wait for the database
WAIT_INTERVAL=1 # Seconds between checks
ELAPSED_TIME=0

echo "Entrypoint: Starting script..."
echo "Entrypoint: Waiting for database $DB_HOST:$DB_PORT to be ready..."

# Loop until the database is ready or timeout is reached
while ! pg_isready -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" -d "$DB_NAME" -q; do
  ELAPSED_TIME=$((ELAPSED_TIME + WAIT_INTERVAL))
  if [ "$ELAPSED_TIME" -ge "$WAIT_TIMEOUT" ]; then
    echo "Entrypoint: Timeout reached after $WAIT_TIMEOUT seconds. Database is not ready." >&2
    exit 1
  fi
  echo "Entrypoint: Database not ready yet. Waiting $WAIT_INTERVAL second(s)... (Elapsed: ${ELAPSED_TIME}s)"
  sleep "$WAIT_INTERVAL"
done

echo "Entrypoint: Database is ready!"

# Run Migrations ONCE
echo "Entrypoint: Running database migrations..."
python -m app.db.migrations
# echo "Entrypoint: Running database migrations (2nd time)..." # REMOVED
# python -m app.db.migrations # REMOVED

# Run Seeding
echo "Entrypoint: Running database seeding..."
python -m app.seed

# Start the main application
echo "Entrypoint: Starting Uvicorn server..."
exec uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload