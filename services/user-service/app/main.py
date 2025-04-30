from fastapi import FastAPI
from app.db import Base, engine
from app.api.routes import router as api_router
from app import models  # This will register all models (like UserModel)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

if __name__ == "__main__":
   
    Base.metadata.create_all(bind=engine)


app.include_router(api_router)

@app.get("/")
def root():
    return "User service is running"
