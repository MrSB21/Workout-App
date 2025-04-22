FROM python:3.10

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .
# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
# This includes your app/, models/, db/, database_seed.txt etc.
COPY . .

# Remove all lines related to entrypoint.sh
# COPY entrypoint.sh /app/entrypoint.sh  <- REMOVED
# RUN sed -i 's/\r$//' /app/entrypoint.sh && chmod +x /app/entrypoint.sh <- REMOVED
# ENTRYPOINT ["/app/entrypoint.sh"] <- REMOVED

# Use CMD in shell form to run migrations, seeding, and start the app sequentially.
# Note: This relies on docker-compose 'depends_on' for the database to be ready.
# Change 'python app/seed/__init__.py' back to 'python -m app.seed'
CMD python -m app.db.migrations && python -m app.seed && uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload