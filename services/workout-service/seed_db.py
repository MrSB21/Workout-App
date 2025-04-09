from app.seed.exercise import seed_exercises
from app.db import Base, engine, SessionLocal
from app.db.migrations import run_migrations
from sqlalchemy import text
import traceback

def check_db_connection():
    """Verify database connection is working"""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            print("✅ Database connection successful!")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        print(traceback.format_exc())
        return False

if __name__ == "__main__":
    # Check database connection first
    if check_db_connection():
        try:
            # Run migrations to ensure schema is up to date
            if run_migrations():
                # Seed data
                seed_exercises()
                print("✅ Database seeded successfully!")
            else:
                print("❌ Cannot proceed with seeding due to migration failure.")
        except Exception as e:
            print(f"❌ Error during database setup: {str(e)}")
            print(traceback.format_exc())
    else:
        print("❌ Cannot proceed with seeding due to database connection issues.")