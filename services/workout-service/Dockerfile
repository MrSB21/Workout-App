FROM python:3.10

# Set working directory
WORKDIR /app

# Copy only requirements first (improves caching)
COPY requirements.txt .

# Install dependencies (globally in the container)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Add an entrypoint script to handle migrations and seeding
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Start FastAPI
CMD ["/entrypoint.sh"]