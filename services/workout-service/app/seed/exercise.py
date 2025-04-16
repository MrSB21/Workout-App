from sqlalchemy.orm import Session
from ..db import SessionLocal, engine, Base
from ..models.exercise import Exercise
from ..models.workout import Workout

def seed_exercises():
    db = SessionLocal()
    try:
        # Check if exercises already exist
        existing_count = db.query(Exercise).count()
        if existing_count > 0:
            print(f"Database already has {existing_count} exercises. Skipping seed.")
            return
        
        # Sample exercises
        exercises = [
            Exercise(
                name="Push-up",
                description="A classic bodyweight exercise that targets the chest, shoulders, and triceps.",
                muscle_group="Chest",
                difficulty="Beginner",
                video_url="https://www.youtube.com/watch?v=IODxDxX7oi4"
            ),
            Exercise(
                name="Pull-up",
                description="A compound upper-body exercise that targets the back and biceps.",
                muscle_group="Back",
                difficulty="Intermediate",
                video_url="https://www.youtube.com/watch?v=eGo4IYlbE5g"
            ),
            Exercise(
                name="Squat",
                description="A compound lower-body exercise that targets the quadriceps, hamstrings, and glutes.",
                muscle_group="Legs",
                difficulty="Beginner",
                video_url="https://www.youtube.com/watch?v=aclHkVaku9U"
            ),
            Exercise(
                name="Deadlift",
                description="A compound exercise that targets the lower back, glutes, and hamstrings.",
                muscle_group="Back",
                difficulty="Intermediate",
                video_url="https://www.youtube.com/watch?v=op9kVnSso6Q"
            ),
            Exercise(
                name="Bench Press",
                description="A compound upper-body exercise that targets the chest, shoulders, and triceps.",
                muscle_group="Chest",
                difficulty="Intermediate",
                video_url="https://www.youtube.com/watch?v=rT7DgCr-3pg"
            )
        ]
        
        db.add_all(exercises)
        db.commit()
        print(f"Added {len(exercises)} exercises to the database.")
        
        # Create a sample workout
        workout = Workout(
            name="Full Body Workout",
            description="A comprehensive full body workout",
            difficulty="Intermediate",
            duration=45
        )
        
        db.add(workout)
        db.commit()
        
        # Add exercises to the workout
        workout.exercises.extend([exercises[0], exercises[2], exercises[4]])
        db.commit()
        print(f"Added a sample workout with 3 exercises.")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    seed_exercises()

