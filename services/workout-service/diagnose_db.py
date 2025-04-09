from app.db import engine, SessionLocal, Base
from app.models.exercise import Exercise
from sqlalchemy import text
import os
import traceback

def check_environment():
    """Check environment variables related to database connection"""
    print("Checking environment variables...")
    db_url = os.environ.get("DATABASE_URL", "Not set")
    print(f"DATABASE_URL: {db_url}")
    
    # Check other environment variables
    for key, value in os.environ.items():
        if "DB" in key.upper() or "DATABASE" in key.upper() or "POSTGRES" in key.upper():
            print(f"{key}: {value}")

def check_connection():
    """Test database connection"""
    print("\nTesting database connection...")
    try:
        with engine.connect() as conn:
            # Use text() to create an executable SQL statement
            result = conn.execute(text("SELECT 1"))
            print("✅ Connection successful!")
            return True
    except Exception as e:
        print(f"❌ Connection failed: {str(e)}")
        print(traceback.format_exc())
        return False

def check_tables():
    """Check if tables exist and have data"""
    print("\nChecking database tables...")
    db = SessionLocal()
    try:
        # Check if Exercise table exists and has data
        exercise_count = db.query(Exercise).count()
        print(f"Exercise table exists with {exercise_count} records")
        
        if exercise_count > 0:
            # Get first exercise to verify data structure
            first_exercise = db.query(Exercise).first()
            print(f"Sample exercise: {first_exercise.name} (ID: {first_exercise.id})")
            print(f"Fields: {first_exercise.__dict__}")
        return True
    except Exception as e:
        print(f"❌ Error checking tables: {str(e)}")
        print(traceback.format_exc())
        return False
    finally:
        db.close()

if __name__ == "__main__":
    print("=== Database Diagnostic Tool ===")
    check_environment()
    
    if check_connection():
        check_tables()
    else:
        print("\n❌ Cannot check tables due to connection failure")
    
    print("\n=== Diagnostic Complete ===")