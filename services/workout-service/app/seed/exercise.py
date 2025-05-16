from sqlalchemy.orm import Session
from ..db import SessionLocal, engine, Base
from ..models.exercise import Exercise
from ..models.workout import Workout

def seed_exercises(db: Session):
    # Check if exercises already exist
    existing_count = db.query(Exercise).count()
    if existing_count > 0:
        print(f"Database already has {existing_count} exercises. Skipping exercise seed.")
        return

    # Exercises based on database_seed.txt
    # Mapping: name -> name, body_area -> muscle_group, target_area -> description, video_link -> video_url
    # Note: 'difficulty' field from Python model is not present in the SQL, setting to None or a default.
    exercises_data = [
  {
    "name": "Ankle Mobility",
    "description": "Mobility exercise for ankles",
    "muscle_group": "Lower Body",
    "difficulty": "Beginner",
    "video_url": "https://youtube.com/shorts/UZK2xRQu7-Q",
    "calorie": 10
  },
  {
    "name": "Arm Rotations",
    "description": "Warm up exercise for arms",
    "muscle_group": "Upper Body",
    "difficulty": "Beginner",
    "video_url": "https://youtu.be/UVMEnIaY8aU",
    "calorie": 15
  },
  {
    "name": "Assault Bikes",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/4zT0bBOqB2I",
    "calorie": 120
  },
  {
    "name": "Back Hyperextensions",
    "description": "Upper Body",
    "muscle_group": "Warm Up",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/5_ejbGfdAQE",
    "calorie": 25
  },
  {
    "name": "Back rows",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/GZbfZ033f74",
    "calorie": 70
  },
  {
    "name": "Bench Press",
    "description": "Chest",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/hWbUlkb5Ms4",
    "calorie": 80
  },
  {
    "name": "Bicep Curls",
    "description": "Arms",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/MKWBV29S6c0",
    "calorie": 35
  },
  {
    "name": "Cable chest flys",
    "description": "Chest",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/Cj6P91eFXkM",
    "calorie": 45
  },
  {
    "name": "Calf Raises",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/eMTy3qylqnE",
    "calorie": 25
  },
  {
    "name": "Cat and Cow",
    "description": "Warm Up",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/ESJ6Ghvgr6k",
    "calorie": 15
  },
  {
    "name": "Chest Dips",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/2z8JmcrW-As",
    "calorie": 75
  },
  {
    "name": "Chest Flys",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/eozdVDA78K0",
    "calorie": 45
  },
  {
    "name": "Dips",
    "description": "Chest",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/ci5tcFgIntI",
    "calorie": 75
  },
  {
    "name": "Dumbell Curls",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/ykJmrZ5v0Oo",
    "calorie": 35
  },
  {
    "name": "Dumbell Shoulder Press",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/qEwKCR5JCog",
    "calorie": 70
  },
  {
    "name": "Dynamic Hip rotations",
    "description": "Warm Up",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/4s83WKw-LZM",
    "calorie": 15
  },
  {
    "name": "Face Pulls",
    "description": "Back",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/IeOqdw9WI90",
    "calorie": 30
  },
  {
    "name": "Flat Dumbell Press",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/vcBig73ojpE",
    "calorie": 80
  },
  {
    "name": "Front Raise",
    "description": "Shoulder",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/hRJ6tR5-if0",
    "calorie": 30
  },
  {
    "name": "Hammer Curls",
    "description": "Arms",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/8H5oWMNWWeQ",
    "calorie": 35
  },
  {
    "name": "Hamstring Curls",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/eKGgmvTVHDg",
    "calorie": 40
  },
  {
    "name": "Incline Chest Press",
    "description": "Chest",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/AUJtWOQRHPI",
    "calorie": 80
  },
  {
    "name": "Incline Treadmill Walk",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/jwXBI2bYkEk",
    "calorie": 100
  },
  {
    "name": "Interval Sprints",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/IoSgGCIKzKg",
    "calorie": 150
  },
  {
    "name": "Lat Pulldown",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/CAwf7n6Luuc",
    "calorie": 70
  },
  {
    "name": "Lat Pulldowns",
    "description": "Back",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/bNmvKpJSWKM",
    "calorie": 70
  },
  {
    "name": "Lateral Pulldowns",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/LyUXSRuP7yA",
    "calorie": 70
  },
  {
    "name": "Lateral Raises",
    "description": "Shoulder",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/JIhbYYA1Q90",
    "calorie": 30
  },
  {
    "name": "Leg Press",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/EotSw18oR9w",
    "calorie": 90
  },
  {
    "name": "Pull Ups",
    "description": "Back",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/Dko0_EmuS3g",
    "calorie": 75
  },
  {
    "name": "Push Ups",
    "description": "Chest",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/UIcct-7b6oE",
    "calorie": 60
  },
  {
    "name": "Pushups",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/IODxDxX7oi4",
    "calorie": 60
  },
  {
    "name": "Quad extensions",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/YyvSfVjQeL0",
    "calorie": 40
  },
  {
    "name": "Rear Delt Flys",
    "description": "Shoulder",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/nlkF7_2O_Lw",
    "calorie": 30
  },
  {
    "name": "Rope Pushdown",
    "description": "Arms",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/-xa-6cQaZKY",
    "calorie": 35
  },
  {
    "name": "Seated Back Rows",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/HJSVR_67OlM",
    "calorie": 65
  },
  {
    "name": "Seated Leg Curls",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/Orxowest56U",
    "calorie": 40
  },
  {
    "name": "Seated Shoulder Press",
    "description": "Shoulder",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/HzIiNhHhhtA",
    "calorie": 65
  },
  {
    "name": "Shoulder Rotations",
    "description": "Upper Body",
    "muscle_group": "Warm Up",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/HRrp3AGt2nE",
    "calorie": 15
  },
  {
    "name": "Shrugs",
    "description": "Shoulder",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/_t3lrPI6Ns4",
    "calorie": 25
  },
  {
    "name": "Sitting Shoulder Press",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/B-aVuyhvLHU",
    "calorie": 65
  },
  {
    "name": "Squats",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/MLoZuAkIyZI",
    "calorie": 100
  },
  {
    "name": "Standing Military Press",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/2yjwXTZQDDI",
    "calorie": 75
  },
  {
    "name": "T Bar Rows",
    "description": "Back",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/yPis7nlbqdY",
    "calorie": 75
  },
  {
    "name": "Torso Twists",
    "description": "Upper Body",
    "muscle_group": "Warm Up",
    "difficulty": "Intermediate",
    "video_url": "https://youtube.com/shorts/CKJhSlc1L6o",
    "calorie": 20
  },
  {
    "name": "Tricep  Pushdowns",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/6Fzep104f0s",
    "calorie": 35
  },
  {
    "name": "Tricep Pushdown",
    "description": "Arms",
    "muscle_group": "Upper Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/6Fzep104f0s",
    "calorie": 35
  },
  {
    "name": "Tricep Pushdowns",
    "description": "General strength or conditioning exercise",
    "muscle_group": "Full Body",
    "difficulty": "Intermediate",
    "video_url": None,
    "calorie": 35
  },
  {
    "name": "Walking Lunges",
    "description": "Legs",
    "muscle_group": "Lower Body",
    "difficulty": "Intermediate",
    "video_url": "https://youtu.be/tQNktxPkSeE",
    "calorie": 85
  }
]

    # Ensure all dictionaries have the required keys before creating Exercise objects
    processed_exercises = []
    for data in exercises_data:
        # Provide default values if keys are missing, matching the model's optional fields
        processed_data = {
            "name": data.get("name"),
            "description": data.get("description"),
            "muscle_group": data.get("muscle_group"),
            "difficulty": data.get("difficulty"),
            "video_url": data.get("video_url"),
            "calorie": data.get("calorie")
        }
        # Filter out entries with None name, as it's required
        if processed_data["name"]:
            processed_exercises.append(processed_data)
        else:
             print(f"⚠️ Skipping exercise data due to missing name: {data}")

    # Create Exercise objects using the processed data
    for exercise_data in processed_exercises:
        existing = db.query(Exercise).filter_by(name=exercise_data["name"]).first()
        if not existing:
            # Use ** to unpack the dictionary with corrected keys
            exercise = Exercise(**exercise_data)
            db.add(exercise)
        else:
            print(f"Exercise '{exercise_data['name']}' already exists, skipping.")

    try:
        db.commit()
    except Exception as e:
        print(f"❌ Error committing exercises: {e}")
        db.rollback()
        raise # Re-raise the exception after rollback

def seed_workouts(db: Session):
    # Example workout data
    workouts_data = [
        {
            "name": "Fat Loss Workout",
            "description": "Workout designed for fat loss",
            "duration_minutes": 60,
            "user_id": 1  # Use user ID 1 for default workouts
        },
        # ... Add other workout templates
    ]

    for workout_data in workouts_data:
        existing = db.query(Workout).filter_by(
            name=workout_data["name"],
            user_id=workout_data["user_id"]
        ).first()
        if not existing:
            workout = Workout(**workout_data)
            db.add(workout)
    
    db.commit()

def seed_all():
    db = SessionLocal()
    try:
        seed_exercises(db)
        seed_workouts(db)
    except Exception as e:
        print(f"Error seeding exercises: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    # Ensure tables are created before seeding
    # Base.metadata.create_all(bind=engine) # This might be handled by migrations now
    print("Attempting to seed exercises...")
    seed_all()
    print("Exercise seeding process finished.")

    