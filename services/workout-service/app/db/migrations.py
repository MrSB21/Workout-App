import logging
from sqlalchemy import inspect, text
from . import Base, engine
import traceback

# Import all your models here so they are registered with Base
from ..models.exercise import Exercise
from ..models.workout import Workout
# Add imports for any other models...

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

def run_migrations():
    log.info("Running database migrations...")
    inspector = inspect(engine)

    # Check specifically for the 'exercises' table
    if not inspector.has_table("exercises"):
        log.info("Exercises table doesn't exist. Attempting to create all tables...")
        try:
            Base.metadata.create_all(bind=engine)
            log.info("✅ Base.metadata.create_all(bind=engine) executed.")
            if inspector.has_table("exercises"):
                log.info("✅ Exercises table confirmed created.")
            else:
                log.error("❌ FAILED to create Exercises table after create_all call.")
        except Exception as e:
            log.error(f"❌ Error during Base.metadata.create_all: {e}", exc_info=True)
            raise
    else:
        log.info("✅ Exercises table already exists.")

    # ✅ Check and add 'goal' column to 'workouts' table if missing
    if inspector.has_table("workouts"):
        columns = [col["name"] for col in inspector.get_columns("workouts")]
        if "goal" not in columns:
            log.info("Adding missing 'goal' column to workouts table...")
            try:
                with engine.connect() as conn:
                    conn.execute(text("ALTER TABLE workouts ADD COLUMN goal TEXT"))
                    log.info("✅ 'goal' column (supports Weight Loss, Muscle Gain, Body Recomposition) added to workouts table.")
            except Exception as e:
                log.error(f"❌ Failed to add 'goal' column: {e}")
                traceback.print_exc()
        else:
            log.info("✅ 'goal' column already exists in workouts table.")
    else:
        log.warning("⚠ 'workouts' table does not exist yet. Skipping goal column check.")

    log.info("✅ Database schema check finished.")

if __name__ == "__main__":
    run_migrations()

