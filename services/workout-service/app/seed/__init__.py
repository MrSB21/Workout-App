# This file is intentionally left empty to make the directory a Python package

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
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()