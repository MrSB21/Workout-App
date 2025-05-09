from fastapi import APIRouter, Depends, HTTPException, status, Query, Body
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from enum import Enum
import logging
import random

from ..db import get_db
from ..models.workout import Workout, WorkoutCreate, WorkoutUpdate, WorkoutResponse, GoalEnum
from ..models.exercise import Exercise

# Configure logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Initialize router
router = APIRouter(prefix="/api/v1/workouts", tags=["workouts"])

# ─── Enum for Goal Filtering ─────────────────────────
class Goal(str, Enum):
    weight_loss = "Weight Loss"
    muscle_gain = "Muscle Gain"
    body_recomposition = "Body Recomposition"

# ─── GET All Workouts with Goal Filter ───────────────
@router.get("/", response_model=List[WorkoutResponse])
async def get_workouts(
    user_id: str,
    goal: Optional[Goal] = Query(None, description="Filter workouts by goal: Weight Loss, Muscle Gain, or Body Recomposition"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all workouts for a specific user, optionally filtered by goal."""
    logger.debug(f"Getting workouts for user_id: {user_id}, goal: {goal}, skip: {skip}, limit: {limit}")
    query = db.query(Workout).filter(Workout.user_id == user_id)
    if goal:
        query = query.filter(Workout.goal.ilike(goal.value))
    return query.offset(skip).limit(limit).all()

# ─── POST Create Workout Based on Goal ───────────────
@router.post("/goal", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
async def create_workout_from_goal(
    user_id: str,
    goal_data: dict = Body(..., description="The user's fitness goal"),
    db: Session = Depends(get_db)
):
    """Create a new workout for a user based on their fitness goal using seeded templates."""
    try:
        goal_str = goal_data.get("goal")
        valid_goals = [g.value for g in GoalEnum]

        if goal_str not in valid_goals:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid goal. Must be one of: {', '.join(valid_goals)}"
            )

        template_workouts = db.query(Workout).filter(Workout.goal == goal_str).all()

        if not template_workouts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No workout templates found for goal: {goal_str}"
            )

        template = random.choice(template_workouts)
        new_workout = Workout(
            user_id=user_id,
            name=f"{template.name} (Personalized)",
            description=template.description,
            duration_minutes=template.duration_minutes,
            calories_burned=template.calories_burned,
            goal=goal_str,
            completed=False
        )

        new_workout.exercises.extend(template.exercises)
        db.add(new_workout)
        db.commit()
        db.refresh(new_workout)

        return new_workout

    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing required field: 'goal'"
        )
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing request: {str(e)}"
        )

# ─── POST Create Workout Program for User ───────────────
@router.post("/program", response_model=List[WorkoutResponse], status_code=status.HTTP_201_CREATED)
async def create_workout_program(
    user_id: str,
    goal_data: dict = Body(..., description="The user's fitness goal"),
    db: Session = Depends(get_db)
):
    """Create a complete workout program (multiple sessions) for a user based on their fitness goal."""
    try:
        goal_str = goal_data.get("goal")
        valid_goals = [g.value for g in GoalEnum]

        if goal_str not in valid_goals:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid goal. Must be one of: {', '.join(valid_goals)}"
            )

        template_workouts = db.query(Workout).filter(Workout.goal == goal_str).all()

        if not template_workouts:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No workout templates found for goal: {goal_str}"
            )

        created_workouts = []

        for template in template_workouts:
            new_workout = Workout(
                user_id=user_id,
                name=f"{template.name} (Personalized)",
                description=template.description,
                duration_minutes=template.duration_minutes,
                calories_burned=template.calories_burned,
                goal=goal_str,
                completed=False
            )

            new_workout.exercises.extend(template.exercises)
            db.add(new_workout)
            created_workouts.append(new_workout)

        db.commit()

        for workout in created_workouts:
            db.refresh(workout)

        return created_workouts

    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing required field: 'goal'"
        )
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing request: {str(e)}"
        )

# ─── POST Create Workout ──────────────────────────────
@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
async def create_workout(
    workout: WorkoutCreate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Create a new workout for a user."""
    workout_data = workout.model_dump(exclude={"exercise_ids"})
    db_workout = Workout(**workout_data, user_id=user_id)

    if workout.exercise_ids:
        for exercise_id in workout.exercise_ids:
            exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
            if not exercise:
                raise HTTPException(status_code=404, detail=f"Exercise {exercise_id} not found")
            db_workout.exercises.append(exercise)

    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

# ─── GET Workout by ID ────────────────────────────────
@router.get("/{workout_id}", response_model=WorkoutResponse)
async def get_workout(
    workout_id: int,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Get a specific workout by ID."""
    workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if not workout:
        raise HTTPException(status_code=404, detail="Workout not found")
    return workout

# ─── PUT Update Workout ───────────────────────────────
@router.put("/{workout_id}", response_model=WorkoutResponse)
async def update_workout(
    workout_id: int,
    workout_update: WorkoutUpdate,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Update a specific workout."""
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    update_data = workout_update.model_dump(exclude={"exercise_ids"}, exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_workout, key, value)

    if workout_update.exercise_ids is not None:
        db_workout.exercises = []
        for exercise_id in workout_update.exercise_ids:
            exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
            if not exercise:
                raise HTTPException(status_code=404, detail=f"Exercise {exercise_id} not found")
            db_workout.exercises.append(exercise)

    db.commit()
    db.refresh(db_workout)
    return db_workout

# ─── DELETE Workout ───────────────────────────────────
@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workout(
    workout_id: int,
    user_id: str,
    db: Session = Depends(get_db)
):
    """Delete a specific workout."""
    db_workout = db.query(Workout).filter(Workout.id == workout_id, Workout.user_id == user_id).first()
    if not db_workout:
        raise HTTPException(status_code=404, detail="Workout not found")

    db.delete(db_workout)
    db.commit()

