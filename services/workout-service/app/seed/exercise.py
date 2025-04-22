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
            # Use 'description' and 'muscle_group' instead of 'target_area' and 'body_area'
            "description": "Mobility exercise for ankles", # Changed from target_area if it was used
            "muscle_group": "Lower Body", # Changed from body_area
            "difficulty": "Beginner",
            "video_url": "https://youtube.com/shorts/UZK2xRQu7-Q?si=Y1tHxUEuOOql7TMe"
        },
        {
            "name": "Arm Rotations",
            "description": "Warm up exercise for arms", # Changed from target_area if it was used
            "muscle_group": "Upper Body", # Changed from body_area
            "difficulty": "Beginner",
            "video_url": "https://youtu.be/UVMEnIaY8aU?si=HirxIJjCiXyqnqfI"
        },
        # Corrected other entries similarly - ensure all use 'muscle_group' and 'description'
        {'name': 'Assault Bikes', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Back Hyperextensions', 'description': 'Upper Body', 'muscle_group': 'Warm Up', 'video_url': 'https://youtu.be/5_ejbGfdAQE?si=6az83tHzXXyOvmpY', 'difficulty': None}, # Swapped description/muscle_group based on likely intent
        {'name': 'Back rows', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Bench Press', 'description': 'Chest', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/hWbUlkb5Ms4?si=xtS0tMpFGSFxfLR2', 'difficulty': None}, # Corrected field names
        {'name': 'Bicep Curls', 'description': 'Arms', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/MKWBV29S6c0?si=OMgKCWeRUVrb_rkS', 'difficulty': None}, # Corrected field names
        {'name': 'Cable chest flys', 'description': 'Chest', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/Cj6P91eFXkM?si=iJobqWG8HEVwk8KW', 'difficulty': None}, # Corrected field names
        {'name': 'Calf Raises', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtu.be/eMTy3qylqnE?si=WiGV-hie5M9X-TF0', 'difficulty': None}, # Corrected field names
        {'name': 'Cat and Cow ', 'description': 'Warm Up', 'muscle_group': 'Lower Body', 'video_url': 'https://youtu.be/ESJ6Ghvgr6k?si=D-c-rluypBqoIzE5', 'difficulty': None}, # Corrected field names
        {'name': 'Chest Dips', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Chest Flys', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Dips', 'description': 'Chest', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/ci5tcFgIntI?si=72qCJctvrsTQEjsU', 'difficulty': None}, # Corrected field names
        {'name': 'Dumbell Curls', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Dumbell Shoulder Press', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Dynamic Hip rotations', 'description': 'Warm Up', 'muscle_group': 'Lower Body', 'video_url': 'https://youtube.com/shorts/4s83WKw-LZM?si=Ip21xNJmZZmbHixz', 'difficulty': None}, # Corrected field names
        {'name': 'Face Pulls', 'description': 'Back', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/IeOqdw9WI90?si=3JDou5GlvcFwgu9i', 'difficulty': None}, # Corrected field names
        {'name': 'Flat Dumbell Press', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Front Raise', 'description': 'Shoulder', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/hRJ6tR5-if0?si=oL5Xfy8VFk_qpVAG', 'difficulty': None}, # Corrected field names
        {'name': 'Hammer Curls', 'description': 'Arms', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/8H5oWMNWWeQ?si=1-n79RSnJat1DlbV', 'difficulty': None}, # Corrected field names
        {'name': 'Hamstring Curls', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtube.com/shorts/eKGgmvTVHDg?si=-sgUgb6F4KJPXA6t', 'difficulty': None}, # Corrected field names
        {'name': 'Incline Chest Press', 'description': 'Chest', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/AUJtWOQRHPI?si=Iv1PZLynArRswBWi', 'difficulty': None}, # Corrected field names
        {'name': 'Incline Treadmill Walk', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Interval Sprints', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Lat Pulldown', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Lat Pulldowns', 'description': 'Back', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/bNmvKpJSWKM?si=Ta-e7hCwxpmUzC1t', 'difficulty': None}, # Corrected field names
        {'name': 'Lateral Pulldowns', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Lateral Raises', 'description': 'Shoulder', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/JIhbYYA1Q90?si=xR6FmVu_KatcpeBx', 'difficulty': None}, # Corrected field names
        {'name': 'Leg Press', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtube.com/shorts/EotSw18oR9w?si=Pi7DAQMNNC5AyO0j', 'difficulty': None}, # Corrected field names
        {'name': 'Pull Ups', 'description': 'Back', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/Dko0_EmuS3g?si=n6bs4Z5vbUvL7kPS', 'difficulty': None}, # Corrected field names
        {'name': 'Push Ups', 'description': 'Chest', 'muscle_group': 'Upper Body', 'video_url': 'https://youtube.com/shorts/UIcct-7b6oE?si=YuN3a8RjLsF_SNuR', 'difficulty': None}, # Corrected field names
        {'name': 'Pushups', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Quad extensions', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Rear Delt Flys', 'description': 'Shoulder', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/nlkF7_2O_Lw?si=yLKbFj6g70WDLijS', 'difficulty': None}, # Corrected field names
        {'name': 'Rope Pushdown', 'description': 'Arms', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/-xa-6cQaZKY?si=0V2T4Ug4_rxINpgb', 'difficulty': None}, # Corrected field names
        {'name': 'Seated Back Rows', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Seated Leg Curls', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtu.be/Orxowest56U?si=pl5WpzgeZj8XCP6F', 'difficulty': None}, # Corrected field names
        {'name': 'Seated Shoulder Press', 'description': 'Shoulder', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/HzIiNhHhhtA?si=dCmS6Yaa_j6iKU3B', 'difficulty': None}, # Corrected field names
        {'name': 'Shoulder Rotations', 'description': 'Upper Body', 'muscle_group': 'Warm Up', 'video_url': 'https://youtube.com/shorts/HRrp3AGt2nE?si=p35FDuTHvgfCrJn4', 'difficulty': None}, # Swapped description/muscle_group based on likely intent
        {'name': 'Shrugs', 'description': 'Shoulder', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/_t3lrPI6Ns4?si=qEYOl7Kt1cTbzySC', 'difficulty': None}, # Corrected field names
        {'name': 'Sitting Shoulder Press', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Squats', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtube.com/shorts/MLoZuAkIyZI?si=RWI8LH6-fdQALYhL', 'difficulty': None}, # Corrected field names
        {'name': 'Standing Military Press', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'T Bar Rows', 'description': 'Back', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/yPis7nlbqdY?si=-Tec7POU8VALFDBc', 'difficulty': None}, # Corrected field names
        {'name': 'Torso Twists', 'description': 'Upper Body', 'muscle_group': 'Warm Up', 'video_url': 'https://youtube.com/shorts/CKJhSlc1L6o?si=5awkUV9z_94hPCH-', 'difficulty': None}, # Swapped description/muscle_group based on likely intent
        {'name': 'Tricep  Pushdowns', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        # Note: Corrected name 'Tricep Pushdown   ' to 'Tricep Pushdown' and fields
        {'name': 'Tricep Pushdown', 'description': 'Arms', 'muscle_group': 'Upper Body', 'video_url': 'https://youtu.be/6Fzep104f0s?si=S0NlTW03j__xpct5', 'difficulty': None},
        {'name': 'Tricep Pushdowns', 'description': None, 'muscle_group': None, 'video_url': None, 'difficulty': None}, # Added missing fields
        {'name': 'Walking Lunges', 'description': 'Legs', 'muscle_group': 'Lower Body', 'video_url': 'https://youtu.be/tQNktxPkSeE?si=_qAu0NLvB8JTr469', 'difficulty': None} # Corrected field names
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
            "video_url": data.get("video_url")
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
            "user_id": "system"  # Use a system user ID for default workouts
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

    