from fastapi import APIRouter
from .routes import router as routes_router
from .exercise_routes import router as exercise_router

api_router = APIRouter()
api_router.include_router(routes_router)
api_router.include_router(exercise_router)

