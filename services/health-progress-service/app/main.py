from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import health_routes, progress_routes
from app.db import engine
from app.models import Base

app = FastAPI(
    title="Health Progress Service",
    version="0.1.0",
    description="Tracks user weight, height, BMI, and progress logs.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(health_routes.router)
app.include_router(progress_routes.router)
