import requests
from app.models.workout import Workout
from app.models.exercise import Exercise
from app.db import SessionLocal
from sqlalchemy.orm import Session

# URL to fetch users from user-service (Docker network name)
USER_SERVICE_URL = "http://user-service:8001/users"

# Fetch all user IDs from the user microservice
def get_user_ids():
    try:
        response = requests.get(USER_SERVICE_URL, timeout=5)
        response.raise_for_status()
        users = response.json()
        return [user["id"] for user in users if "id" in user]
    except Exception as e:
        print(f"❌ Failed to fetch users from user-service: {e}")
        # Return a default user ID for testing when user service is not available
        return ["1"]

# Workout plans based on database_seed.txt
workout_data = [
    {
        "name": "Muscle Gain - Session 1",
        "description": "Muscle Gain Program - Upper Focus",
        "duration_minutes": 50,
        "calories_burned": 400,
        "completed": False,
        "exercises": [
            # Use "Push Ups" to match cleaned name from exercise.py
            {"name": "Push Ups"}, {"name": "Incline Chest Press"}, {"name": "Standing Military Press"},
            {"name": "Flat Dumbell Press"}, {"name": "Lateral Raises"}, {"name": "Chest Dips"}, {"name": "Tricep Pushdown"}
        ]
    },
    {
        "name": "Muscle Gain - Session 2",
        "description": "Muscle Gain Program - Lower Focus",
        "duration_minutes": 50,
        "calories_burned": 400,
        "completed": False,
        "exercises": [
            {"name": "Squats"}, {"name": "Quad extensions"}, {"name": "Hamstring Curls"},
            # Use "Lat Pulldowns" to match cleaned name from exercise.py
            {"name": "Lat Pulldowns"}, {"name": "T Bar Rows"}, {"name": "Face Pulls"},
            {"name": "Bicep Curls"}, {"name": "Hammer Curls"}
        ]
    },
    {
        "name": "Body Recomposition - Session 1",
        "description": "Body Recomp - Upper + Cardio Blend",
        "duration_minutes": 45,
        "calories_burned": 380,
        "completed": False,
        "exercises": [
            {"name": "Interval Sprints"},
            # Use "Push Ups"
            {"name": "Push Ups"}, {"name": "Incline Chest Press"},
            # Use "Seated Shoulder Press" to match cleaned name from exercise.py
            {"name": "Seated Shoulder Press"}, {"name": "Bench Press"}, {"name": "Lateral Raises"},
            {"name": "Chest Flys"}, {"name": "Tricep Pushdown"}
        ]
    },
    {
        "name": "Body Recomposition - Session 2",
        "description": "Body Recomp - Lower + Pull Focus",
        "duration_minutes": 45,
        "calories_burned": 370,
        "completed": False,
        "exercises": [
            {"name": "Squats"}, {"name": "Quad extensions"}, {"name": "Hamstring Curls"},
            # Use "Lat Pulldowns"
            {"name": "Lat Pulldowns"}, {"name": "Seated Back Rows"}, {"name": "Face Pulls"},
            {"name": "Bicep Curls"}, {"name": "Hammer Curls"}
        ]
    },
    {
        "name": "Fatloss",
        "description": "High intensity fat loss workout",
        "duration_minutes": 30,
        "calories_burned": 450,
        "completed": False,
        "exercises": [
            {"name": "Interval Sprints"},
            # Use "Push Ups"
            {"name": "Push Ups"},
            # Use "Seated Shoulder Press"
            {"name": "Seated Shoulder Press"},
            # Use "Lat Pulldowns"
            {"name": "Lat Pulldowns"}, {"name": "Chest Flys"}, {"name": "Back rows"},
            {"name": "Bicep Curls"}, {"name": "Tricep Pushdown"}, {"name": "Squats"}
        ]
    }
]

# Seed workout plans for each user
def seed_workouts(db: Session):
    # First get all exercises to map their IDs
    exercises = {ex.name: ex.id for ex in db.query(Exercise).all()}
    
    workouts = [
        {
            "name": "Fat Loss Workout",
            "description": "High intensity fat loss workout",
            "duration_minutes": 45,
            "exercise_names": ["Incline Treadmill Walk", "Quad extensions", "Dynamic Hip rotations", "Lat Pulldown", "Back rows", "Dumbell Curls", "Tricep Pushdowns", "Tricep Pushdown", "Assault Bikes"]
        },
        {
            "name": "Muscle Gain Session 1",
            "description": "Upper body focused muscle gain workout",
            "duration_minutes": 60,
            "exercise_names": ["Quad extensions", "Incline Chest Press", "T Bar Rows", "Flat Dumbell Press", "Lateral Raises", "Chest Dips", "Tricep Pushdown"]
        },
        {
            "name": "Muscle Gain Session 2",
            "description": "Lower body focused muscle gain workout",
            "duration_minutes": 60,
            "exercise_names": ["Squats", "Seated Leg Curls", "Hamstring Curls", "Lat Pulldowns", "T Bar Rows", "Face Pulls", "Bicep Curls", "Hammer Curls"]
        },
        {
            "name": "Body Recomposition Session 1",
            "description": "Full body recomposition workout",
            "duration_minutes": 60,
            "exercise_names": ["Incline Treadmill Walk", "Quad extensions", "Incline Chest Press", "Pull Ups", "Bench Press", "Chest Dips", "Tricep Pushdown"]
        },
        {
            "name": "Body Recomposition Session 2",
            "description": "Full body recomposition workout",
            "duration_minutes": 60,
            "exercise_names": ["Squats", "Seated Leg Curls", "Hamstring Curls", "Lat Pulldowns", "Seated Shoulder Press", "Face Pulls", "Bicep Curls", "Hammer Curls"]
        }
    ]

    for workout_data in workouts:
        # Check if workout already exists
        existing = db.query(Workout).filter(Workout.name == workout_data["name"]).first()
        if not existing:
            workout = Workout(
                name=workout_data["name"],
                description=workout_data["description"],
                duration_minutes=workout_data["duration_minutes"],
                user_id=1  # System user for seeded workouts -> Changed to user ID 1
            )
            
            # Add exercises to workout
            for ex_name in workout_data["exercise_names"]:
                if ex_name in exercises:
                    ex = db.query(Exercise).get(exercises[ex_name])
                    if ex:
                        workout.exercises.append(ex)
            
            db.add(workout)
    
    db.commit()

# Entry point
if __name__ == "__main__":
    db = SessionLocal()
    seed_workouts(db)
    db.close()

