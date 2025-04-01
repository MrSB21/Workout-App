FROM python:3.10

# Set working directory
WORKDIR /app

# Copy only requirements first (improves caching)
COPY requirements.txt .

# Install dependencies (globally in the container)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000", "--reload"]
