
# Health Progress Service

This service handles the user's body info like height, weight, BMI, and their weight tracking over time. It’s one of the microservices in our gym/workout app project.

## Project Structure

```
health-progress-service/
├── app/
│   ├── main.py        # Starts the FastAPI app
│   ├── db.py          # Connects to PostgreSQL
│   ├── models.py      # Database models: Health, Progress
│   ├── schemas.py     # Input/output formats (Pydantic)
│   └── routes.py      # API endpoints for health and progress
├── .env               # DB credentials for local dev
├── requirements.txt   # Python dependencies
├── README.md          # This file
```

## What it does

- Saves user height, weight and calculates BMI
- Lets users update their body info
- Logs weight updates (e.g. weekly progress)
- Frontend or other services can use these APIs to show progress graphs

## API Endpoints

### `/health`

- `POST /health`: Save user's height and weight
- `GET /health/{user_id}`: Get saved data
- `PUT /health/{user_id}`: Update and recalculate BMI

### `/progress`

- `POST /progress`: Add a new weight log
- `GET /progress/{user_id}`: Get all progress logs for a user

## How to run it

```bash
# Install required packages
pip install -r requirements.txt

# Start the service
uvicorn app.main:app --reload
```

Docs available at: http://localhost:8000/docs

## Notes

- It assumes `user_id` is coming from a different service (like auth/user service)
- Built with FastAPI and PostgreSQL
