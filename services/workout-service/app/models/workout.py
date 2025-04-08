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
        
        

from app.models.workout import Workout
from app.models.exercise import Exercise
from app.db import SessionLocal

def seed_workouts():
    workout_data = [
        {
            "name": "Fat Loss Plan",
            "description": "Full body conditioning",
            "duration_minutes": 50,
            "calories_burned": 400,
            "completed": False,
            "user_id": "user1",
            "exercise_names": [
                "Incline Treadmill Walk", "Pushups", "Dumbell Shoulder Press", "Lat Pulldown", "Chest Flys",
                "Back rows", "Dumbell Curls", "Tricep Pushdowns", "Walking Lunges", "Assault Bikes"
            ]
        },
        {
            "name": "Muscle Gain - Session 1",
            "description": "Upper body hypertrophy",
            "duration_minutes": 60,
            "calories_burned": 450,
            "completed": False,
            "user_id": "user2",
            "exercise_names": [
                "Pushups", "Incline Chest Press", "Standing Military Press", "Flat Dumbell Press", "Lateral Raises",
                "Chest Dips", "Tricep Pushdowns"
            ]
        },
        {
            "name": "Muscle Gain - Session 2",
            "description": "Lower body and back",
            "duration_minutes": 60,
            "calories_burned": 450,
            "completed": False,
            "user_id": "user2",
            "exercise_names": [
                "Squats", "Quad extensions", "Hamstring Curls", "Lateral Pulldowns", "T Bar Rows",
                "Face Pulls", "Bicep Curls", "Hammer Curls"
            ]
        },
        {
            "name": "Body Recomposition - Session 1",
            "description": "Mixed intensity training",
            "duration_minutes": 60,
            "calories_burned": 420,
            "completed": False,
            "user_id": "user3",
            "exercise_names": [
                "Interval Sprints", "Pushups", "Incline Chest Press", "Sitting Shoulder Press", "Bench Press",
                "Lateral Raises", "Chest Flys", "Tricep Pushdowns"
            ]
        },
        {
            "name": "Body Recomposition - Session 2",
            "description": "Lower focus + arms",
            "duration_minutes": 60,
            "calories_burned": 420,
            "completed": False,
            "user_id": "user3",
            "exercise_names": [
                "Squats", "Quad extensions", "Hamstring Curls", "Lateral Pulldowns",
                "Seated Back Rows", "Face Pulls", "Bicep Curls", "Hammer Curls"
            ]
        }
    ]

    db = SessionLocal()

    for data in workout_data:
        existing = db.query(Workout).filter_by(name=data["name"], user_id=data["user_id"]).first()
        if existing:
            print(f"Workout '{data['name']}' for user '{data['user_id']}' already exists.")
            continue

        workout = Workout(
            name=data["name"],
            description=data["description"],
            duration_minutes=data["duration_minutes"],
            calories_burned=data["calories_burned"],
            completed=data["completed"],
            user_id=data["user_id"]
        )

        exercises = db.query(Exercise).filter(Exercise.name.in_(data["exercise_names"])).all()
        found_names = [e.name for e in exercises]
        missing = set(data["exercise_names"]) - set(found_names)
        if missing:
            print(f" Missing exercises for workout '{data['name']}': {missing}")

        workout.exercises.extend(exercises)
        db.add(workout)

    db.commit()
    db.close()
    print(" Detailed workouts seeded.")

if __name__ == "__main__":
    seed_workouts()
