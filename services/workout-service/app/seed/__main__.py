import sys # Import sys module
from sqlalchemy.orm import Session
from app.db import SessionLocal
from .exercise import seed_exercises
from .workout import seed_workouts

def seed_database():
    db = SessionLocal()
    try:
        # Seed exercises first since workouts depend on them
        seed_exercises(db)
        print("✅ Exercises seeded successfully")

        # Then seed workouts
        seed_workouts(db)
        print("✅ Workouts seeded successfully")

    except Exception as e:
        print(f"❌ Error during seeding: {e}")
        db.rollback()
        sys.exit(1) # Exit with a non-zero status code on error
    finally:
        db.close()

if __name__ == "__main__":
    print("Starting database seeding via __main__.py...") # Added print statement
    seed_database()
    print("Database seeding finished.") # Added print statement