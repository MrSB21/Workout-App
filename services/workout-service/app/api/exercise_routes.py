from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models.exercise import Exercise, ExerciseCreate, ExerciseUpdate, ExerciseResponse
from typing import List
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Define router at the top
router = APIRouter(prefix="/api/v1/exercises", tags=["exercises"])

@router.get("/", response_model=List[ExerciseResponse])
async def get_exercises(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all exercises with pagination."""
    logger.debug(f"Getting exercises, skip: {skip}, limit: {limit}")
    exercises = db.query(Exercise).offset(skip).limit(limit).all()
    return exercises

@router.post("/", response_model=ExerciseResponse, status_code=status.HTTP_201_CREATED)
async def create_exercise(
    exercise: ExerciseCreate,
    db: Session = Depends(get_db)
):
    """Create a new exercise."""
    logger.debug(f"Creating exercise: {exercise.name}")
    db_exercise = Exercise(**exercise.model_dump())
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    logger.debug(f"Exercise created with ID: {db_exercise.id}")
    return db_exercise

@router.get("/{exercise_id}", response_model=ExerciseResponse)
async def get_exercise(
    exercise_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific exercise by ID."""
    logger.debug(f"Getting exercise_id: {exercise_id}")
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    if not exercise:
        logger.warning(f"Exercise {exercise_id} not found")
        raise HTTPException(status_code=404, detail="Exercise not found")
    return exercise

@router.put("/{exercise_id}", response_model=ExerciseResponse)
async def update_exercise(
    exercise_id: int,
    exercise: ExerciseUpdate,
    db: Session = Depends(get_db)
):
    """Update a specific exercise."""
    logger.debug(f"Updating exercise_id: {exercise_id}")
    db_exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    if not db_exercise:
        logger.warning(f"Exercise {exercise_id} not found")
        raise HTTPException(status_code=404, detail="Exercise not found")
    
    update_data = exercise.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_exercise, key, value)
    
    db.commit()
    db.refresh(db_exercise)
    return db_exercise

@router.delete("/{exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exercise(
    exercise_id: int,
    db: Session = Depends(get_db)
):
    """Delete a specific exercise."""
    logger.debug(f"Deleting exercise_id: {exercise_id}")
    db_exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    if not db_exercise:
        logger.warning(f"Exercise {exercise_id} not found")
        raise HTTPException(status_code=404, detail="Exercise not found")
    
    db.delete(db_exercise)
    db.commit()
    return None