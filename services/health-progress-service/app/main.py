from fastapi import FastAPI
from app.api import router            
from app.db import engine
from app.models import Base
from fastapi.middleware.cors import CORSMiddleware

def create_app() -> FastAPI:
    app = FastAPI(
        title="Health Progress Service",
        version="0.1.0",
        description="Tracks user weight, height, BMI, and progress logs."
    )

    app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

    Base.metadata.create_all(bind=engine)
    app.include_router(router)
    return app

app = create_app()
