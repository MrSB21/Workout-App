from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from ..db import Base
from .exercise import ExerciseResponse
from .exercise import Exercise
from .exercise import workout_exercise

class Workout(Base):
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    calories_burned = Column(Float, nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship with exercises
    exercises = relationship("Exercise", secondary=workout_exercise, back_populates="workouts")
    


class WorkoutBase(BaseModel):
    name: str
    description: Optional[str] = None
    duration_minutes: Optional[int] = None
    calories_burned: Optional[float] = None
    completed: bool = False

class WorkoutCreate(WorkoutBase):
    exercise_ids: Optional[List[int]] = None  # Allow adding exercises during creation

class WorkoutUpdate(WorkoutBase):
    name: Optional[str] = None
    completed: Optional[bool] = None
    exercise_ids: Optional[List[int]] = None  # Allow updating exercises

class WorkoutResponse(WorkoutBase):
    id: int
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    exercises: List[ExerciseResponse] = []  # Include exercises in the response

    class Config:
        from_attributes = True
        
        




