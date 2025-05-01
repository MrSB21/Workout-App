from fastapi import FastAPI
from app.db import Base, engine
from fastapi import FastAPI
from app.db import Base, engine
from app.api.routes import router as api_router
from app import models
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def init_db():
    Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get("/")
def root():
    return "User service is running"
