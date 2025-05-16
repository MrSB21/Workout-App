from sqlalchemy import Column, Integer, String, Float, DateTime, Table, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from ..db import Base, SessionLocal

# ─── Junction table for Workout ↔ Exercise ───────────
workout_exercise = Table(
    "workout_exercise",
    Base.metadata,
    Column("workout_id", Integer, ForeignKey("workouts.id"), primary_key=True),
    Column("exercise_id", Integer, ForeignKey("exercises.id"), primary_key=True),
    extend_existing=True
)

# ─── SQLAlchemy Exercise Model ───────────────────────
class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    muscle_group = Column(String)
    difficulty = Column(String)
    video_url = Column(String, nullable=True)  # Add this line if it's missing
    calorie = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    workouts = relationship("Workout", secondary=workout_exercise, back_populates="exercises")

# ─── Pydantic Schemas ────────────────────────────────
class ExerciseBase(BaseModel):
    name: str
    description: Optional[str] = None
    muscle_group: Optional[str] = None
    difficulty: Optional[str] = None
    video_url: Optional[str] = None
    calorie: Optional[int] = None

class ExerciseCreate(ExerciseBase):
    pass

class ExerciseUpdate(ExerciseBase):
    name: Optional[str] = None

class ExerciseResponse(ExerciseBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


