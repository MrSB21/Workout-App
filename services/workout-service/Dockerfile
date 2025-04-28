FROM python:3.10

# update the package list and install PostgreSQL client
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .
# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entrypoint script
COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

# Copy the rest of the application code
COPY . .

# Set the entrypoint
ENTRYPOINT ["/app/entrypoint.sh"]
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

