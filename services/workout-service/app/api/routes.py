from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models.workout import Workout, WorkoutCreate, WorkoutUpdate, WorkoutResponse
from ..models.exercise import Exercise
from typing import List
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Define router at the top of the file
router = APIRouter(prefix="/workouts", tags=["workouts"])

@router.get("/", response_model=List[WorkoutResponse])
async def get_workouts(
    user_id: str, 
    skip: int = Query(0, ge=0), 
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all workouts for a specific user."""
    logger.debug(f"Getting workouts for user_id: {user_id}, skip: {skip}, limit: {limit}")
    workouts = db.query(Workout).filter(Workout.user_id == user_id).offset(skip).limit(limit).all()
    return workouts

@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
async def create_workout(
    workout: WorkoutCreate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Create a new workout for a user."""
    logger.debug(f"Creating workout for user_id: {user_id}, data: {workout}")
    
    # Create workout without exercise_ids
    workout_data = workout.model_dump(exclude={"exercise_ids"})
    db_workout = Workout(**workout_data, user_id=user_id)
    
    # Add exercises if provided
    if workout.exercise_ids:
        logger.debug(f"Adding exercises: {workout.exercise_ids}")
        for exercise_id in workout.exercise_ids:
            exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
            if not exercise:
                logger.warning(f"Exercise {exercise_id} not found")
                raise HTTPException(status_code=404, detail=f"Exercise {exercise_id} not found")
            db_workout.exercises.append(exercise)
    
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
    """Get a specific workout by ID."""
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
    """Update a specific workout."""
    logger.debug(f"Updating workout_id: {workout_id} for user_id: {user_id}, data: {workout_update}")
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if not db_workout:
        logger.warning(f"Workout {workout_id} not found for user {user_id}")
        raise HTTPException(status_code=404, detail="Workout not found")
    
    # Update workout fields
    update_data = workout_update.model_dump(exclude={"exercise_ids"}, exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_workout, key, value)
    
    # Update exercises if provided
    if workout_update.exercise_ids is not None:
        # Clear existing exercises
        db_workout.exercises = []
        
        # Add new exercises
        for exercise_id in workout_update.exercise_ids:
            exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
            if not exercise:
                logger.warning(f"Exercise {exercise_id} not found")
                raise HTTPException(status_code=404, detail=f"Exercise {exercise_id} not found")
            db_workout.exercises.append(exercise)
    
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workout(
    workout_id: int,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Delete a specific workout."""
    logger.debug(f"Deleting workout_id: {workout_id} for user_id: {user_id}")
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if not db_workout:
        logger.warning(f"Workout {workout_id} not found for user {user_id}")
        raise HTTPException(status_code=404, detail="Workout not found")
    
    db.delete(db_workout)
    db.commit()
    return None

