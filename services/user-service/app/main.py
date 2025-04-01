from fastapi import FastAPI
from db.db import Base, engine
from api import api_router
from models import user

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get("/")
def root():
    return "User service is running"
