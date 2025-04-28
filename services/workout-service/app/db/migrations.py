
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
            # Ensure all models are imported before calling create_all
            Base.metadata.create_all(bind=engine)
            log.info("✅ Base.metadata.create_all(bind=engine) executed.")
            # Verify again after creation attempt
            if inspector.has_table("exercises"):
                 log.info("✅ Exercises table confirmed created.")
            else:
                 log.error("❌ FAILED to create Exercises table after create_all call.")
        except Exception as e:
            log.error(f"❌ Error during Base.metadata.create_all: {e}", exc_info=True)
            # Decide if you want to exit or raise here depending on desired behavior
            raise # Re-raise the exception to potentially stop the entrypoint
    else:
        log.info("✅ Exercises table already exists.")
        # Add checks for other tables or columns if needed for more complex migrations

    log.info("✅ Database schema check finished.") # Changed message slightly

if __name__ == "__main__":
    run_migrations()