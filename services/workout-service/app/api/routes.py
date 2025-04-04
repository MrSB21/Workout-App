from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models.workout import Workout, WorkoutCreate, WorkoutUpdate, WorkoutResponse
from typing import List
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

router = APIRouter(prefix="/workouts", tags=["workouts"])

@router.get("/", response_model=List[WorkoutResponse])
async def get_workouts(
    user_id: str, 
    skip: int = Query(0, ge=0), 
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    Get all workouts for a specific user.
    """
    logger.debug(f"Getting workouts for user_id: {user_id}, skip: {skip}, limit: {limit}")
    workouts = db.query(Workout).filter(Workout.user_id == user_id).offset(skip).limit(limit).all()
    return workouts

@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
async def create_workout(
    workout: WorkoutCreate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Create a new workout for a user.
    """
    logger.debug(f"Creating workout for user_id: {user_id}, data: {workout}")
    db_workout = Workout(**workout.model_dump(), user_id=user_id)
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.get("/{workout_id}", response_model=WorkoutResponse)
async def get_workout(
    workout_id: int,
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Get a specific workout by ID.
    """
    logger.debug(f"Getting workout_id: {workout_id} for user_id: {user_id}")
    workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if workout is None:
        logger.warning(f"Workout {workout_id} not found for user {user_id}")
        raise HTTPException(status_code=404, detail="Workout not found")
    return workout

@router.put("/{workout_id}", response_model=WorkoutResponse)
async def update_workout(
    workout_id: int,
    workout_update: WorkoutUpdate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Update a specific workout.
    """
    logger.debug(f"Updating workout_id: {workout_id} for user_id: {user_id}, data: {workout_update}")
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if db_workout is None:
        logger.warning(f"Workout {workout_id} not found for user {user_id}")
        raise HTTPException(status_code=404, detail="Workout not found")
    
    update_data = workout_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_workout, key, value)
    
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workout(
    workout_id: int,
    user_id: str,
    db: Session = Depends(get_db)
):
    """
    Delete a specific workout.
    """
    logger.debug(f"Deleting workout_id: {workout_id} for user_id: {user_id}")
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if db_workout is None:
        logger.warning(f"Workout {workout_id} not found for user {user_id}")
        raise HTTPException(status_code=404, detail="Workout not found")
    
    db.delete(db_workout)
    db.commit()
    return None