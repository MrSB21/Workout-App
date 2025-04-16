from sqlalchemy import text
from . import engine, Base
import traceback

def run_migrations():
    """Run database migrations to ensure schema is up to date"""
    try:
        print("Running database migrations...")
        
        # Check if video_url column exists in exercises table
        with engine.connect() as conn:
            # Check if exercises table exists
            result = conn.execute(text(
                "SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = 'exercises')"
            ))
            table_exists = result.scalar()
            
            if table_exists:
                # Check if video_url column exists
                result = conn.execute(text(
                    "SELECT EXISTS (SELECT FROM information_schema.columns WHERE table_name = 'exercises' AND column_name = 'video_url')"
                ))
                column_exists = result.scalar()
                
                if not column_exists:
                    print("Adding video_url column to exercises table...")
                    conn.execute(text(
                        "ALTER TABLE exercises ADD COLUMN video_url VARCHAR"
                    ))
                    conn.commit()
                    print("✅ Added video_url column successfully")
                else:
                    print("✅ video_url column already exists")
            else:
                print("Exercises table doesn't exist yet, will be created with Base.metadata.create_all()")
        
        # Create all tables that don't exist yet
        Base.metadata.create_all(bind=engine)
        print("✅ Database schema is up to date")
        return True
    except Exception as e:
        print(f"❌ Migration failed: {str(e)}")
        print(traceback.format_exc())
        return False

if __name__ == "__main__":
    run_migrations()