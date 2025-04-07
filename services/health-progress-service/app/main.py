from fastapi import FastAPI
from app.routes import router
from app.db import engine
from app.models import Base

def create_app() -> FastAPI:
    app = FastAPI(
        title="Health Progress Service",
        version="0.1.0",
        description="Tracks user weight, height, BMI, and progress logs."
    )

    # Create all DB tables
    Base.metadata.create_all(bind=engine)

    # Include routes
    app.include_router(router)

    return app

app = create_app()
