from fastapi import FastAPI
from app.db import Base, engine
from app.api.routes import router as api_router
from app import models  # This will register all models (like UserModel)

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get("/")
def root():
    return "User service is running"
