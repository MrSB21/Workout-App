import requests
from app.models.workout import Workout
from app.models.exercise import Exercise
from app.db import SessionLocal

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
        return []

# Workout plans
workout_data = [
    {
        "name": "Muscle Gain - Session 1",
        "description": "Muscle Gain Program - Upper Focus",
        "duration_minutes": 50,
        "calories_burned": 400,
        "completed": False,
        "exercises": [
            {"name": "Pushups"}, {"name": "Incline Chest Press"}, {"name": "Standing Military Press"},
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
            {"name": "Lateral Pulldowns"}, {"name": "T Bar Rows"}, {"name": "Face Pulls"},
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
            {"name": "Interval Sprints"}, {"name": "Pushups"}, {"name": "Incline Chest Press"},
            {"name": "Sitting Shoulder Press"}, {"name": "Bench Press"}, {"name": "Lateral Raises"},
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
            {"name": "Lateral Pulldowns"}, {"name": "Seated Back Rows"}, {"name": "Face Pulls"},
            {"name": "Bicep Curls"}, {"name": "Hammer Curls"}
        ]
    }
]

# Seed workout plans for each user
def seed_workouts():
    db = SessionLocal()
    user_ids = get_user_ids()

    if not user_ids:
        print("⚠️ No users found from the user-service.")
        return

    for user_id in user_ids:
        for plan in workout_data:
            # Skip if this workout already exists for the user
            existing = db.query(Workout).filter_by(name=plan["name"], user_id=user_id).first()
            if existing:
                print(f"⚠️ Workout '{plan['name']}' already exists for user '{user_id}'")
                continue

            workout = Workout(
                name=plan["name"],
                description=plan["description"],
                duration_minutes=plan["duration_minutes"],
                calories_burned=plan["calories_burned"],
                completed=plan["completed"],
                user_id=user_id
            )

            # Attach exercises by name
            exercise_names = [ex["name"] for ex in plan["exercises"]]
            found_exercises = db.query(Exercise).filter(Exercise.name.in_(exercise_names)).all()
            workout.exercises.extend(found_exercises)

            db.add(workout)

    db.commit()
    db.close()
    print("✅ Workouts successfully seeded for all users.")


# Entry point
if __name__ == "__main__":
    seed_workouts()

