from sqlalchemy import Column, Integer, String, Float, DateTime, Table, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from ..db import Base

# Junction table for many-to-many relationship
workout_exercise = Table(
    "workout_exercise",
    Base.metadata,
    Column("workout_id", Integer, ForeignKey("workouts.id"), primary_key=True),
    Column("exercise_id", Integer, ForeignKey("exercises.id"), primary_key=True)
)

class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    muscle_group = Column(String, nullable=True)
    difficulty = Column(String, nullable=True)
    video_url = Column(String, nullable=True)  # New field
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationship with workouts
    workouts = relationship("Workout", secondary=workout_exercise, back_populates="exercises")

# Pydantic models
class ExerciseBase(BaseModel):
    name: str
    description: Optional[str] = None
    muscle_group: Optional[str] = None
    difficulty: Optional[str] = None
    video_url: Optional[str] = None  #New field

class ExerciseCreate(ExerciseBase):
    pass

class ExerciseUpdate(ExerciseBase):
    name: Optional[str] = None
    description: Optional[str] = None
    muscle_group: Optional[str] = None
    difficulty: Optional[str] = None
    video_url: Optional[str] = None  # New field

class ExerciseResponse(ExerciseBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
        
from app.models.exercise import Exercise
from app.db import SessionLocal

exercise_data = [
    {"name": "Shoulder Rotations", "description": "Warm-up exercise for shoulders", "muscle_group": "Shoulder", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/HRrp3AGt2nE?si=p35FDuTHvgfCrJn4"},
    {"name": "Back Hyperextensions", "description": "Lower back warm-up", "muscle_group": "Back", "difficulty": "Beginner", "video_url": "https://youtu.be/5_ejbGfdAQE?si=6az83tHzXXyOvmpY"},
    {"name": "Arm Rotations", "description": "Warm-up for arms and shoulders", "muscle_group": "Shoulder", "difficulty": "Beginner", "video_url": "https://youtu.be/UVMEnIaY8aU?si=HirxIJjCiXyqnqfI"},
    {"name": "Torso Twists", "description": "Torso mobility warm-up", "muscle_group": "Core", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/CKJhSlc1L6o?si=5awkUV9z_94hPCH-"},
    {"name": "Push Ups", "description": "Bodyweight chest exercise", "muscle_group": "Chest", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/UIcct-7b6oE?si=YuN3a8RjLsF_SNuR"},
    {"name": "Bench Press", "description": "Classic chest pressing movement", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/hWbUlkb5Ms4?si=xtS0tMpFGSFxfLR2"},
    {"name": "Incline Chest Press", "description": "Targets upper chest", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/AUJtWOQRHPI?si=Iv1PZLynArRswBWi"},
    {"name": "Cable Chest Flys", "description": "Chest isolation exercise", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtu.be/Cj6P91eFXkM?si=iJobqWG8HEVwk8KW"},
    {"name": "Dips", "description": "Bodyweight chest and triceps exercise", "muscle_group": "Chest", "difficulty": "Advanced", "video_url": "https://youtube.com/shorts/ci5tcFgIntI?si=72qCJctvrsTQEjsU"},
    {"name": "Seated Shoulder Press", "description": "Overhead press targeting deltoids", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": "https://youtu.be/HzIiNhHhhtA?si=dCmS6Yaa_j6iKU3B"},
    {"name": "Lateral Raises", "description": "Isolation for side deltoids", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/JIhbYYA1Q90?si=xR6FmVu_KatcpeBx"},
    {"name": "Rear Delt Flys", "description": "Rear deltoid isolation", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": "https://youtu.be/nlkF7_2O_Lw?si=yLKbFj6g70WDLijS"},
    {"name": "Front Raise", "description": "Targets front deltoid", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": "https://youtu.be/hRJ6tR5-if0?si=oL5Xfy8VFk_qpVAG"},
    {"name": "Shrugs", "description": "Trapezius muscle activation", "muscle_group": "Shoulder", "difficulty": "Beginner", "video_url": "https://youtu.be/_t3lrPI6Ns4?si=qEYOl7Kt1cTbzySC"},
    {"name": "Pull Ups", "description": "Bodyweight back and biceps", "muscle_group": "Back", "difficulty": "Advanced", "video_url": "https://youtube.com/shorts/Dko0_EmuS3g?si=n6bs4Z5vbUvL7kPS"},
    {"name": "Lat Pulldowns", "description": "Machine back exercise", "muscle_group": "Back", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/bNmvKpJSWKM?si=Ta-e7hCwxpmUzC1t"},
    {"name": "Face Pulls", "description": "Rear delts and traps", "muscle_group": "Back", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/IeOqdw9WI90?si=3JDou5GlvcFwgu9i"},
    {"name": "T Bar Rows", "description": "Compound back movement", "muscle_group": "Back", "difficulty": "Intermediate", "video_url": "https://youtu.be/yPis7nlbqdY?si=-Tec7POU8VALFDBc"},
    {"name": "Bicep Curls", "description": "Biceps isolation exercise", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/MKWBV29S6c0?si=OMgKCWeRUVrb_rkS"},
    {"name": "Hammer Curls", "description": "Forearms and biceps", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/8H5oWMNWWeQ?si=1-n79RSnJat1DlbV"},
    {"name": "Tricep Pushdown", "description": "Triceps isolation", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtu.be/6Fzep104f0s?si=S0NlTW03j__xpct5"},
    {"name": "Rope Pushdown", "description": "Cable triceps movement", "muscle_group": "Arms", "difficulty": "Intermediate", "video_url": "https://youtu.be/-xa-6cQaZKY?si=0V2T4Ug4_rxINpgb"},
    {"name": "Dynamic Hip Rotations", "description": "Lower body mobility", "muscle_group": "Hips", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/4s83WKw-LZM?si=Ip21xNJmZZmbHixz"},
    {"name": "Cat and Cow", "description": "Spine mobility warm-up", "muscle_group": "Back", "difficulty": "Beginner", "video_url": "https://youtu.be/ESJ6Ghvgr6k?si=D-c-rluypBqoIzE5"},
    {"name": "Ankle Mobility", "description": "Pre-squat ankle prep", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/UZK2xRQu7-Q?si=Y1tHxUEuOOql7TMe"},
    {"name": "Squats", "description": "Basic leg compound", "muscle_group": "Legs", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/MLoZuAkIyZI?si=RWI8LH6-fdQALYhL"},
    {"name": "Leg Press", "description": "Machine-based leg compound", "muscle_group": "Legs", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/EotSw18oR9w?si=Pi7DAQMNNC5AyO0j"},
    {"name": "Walking Lunges", "description": "Glutes and quads movement", "muscle_group": "Legs", "difficulty": "Intermediate", "video_url": "https://youtu.be/tQNktxPkSeE?si=_qAu0NLvB8JTr469"},
    {"name": "Hamstring Curls", "description": "Hamstring isolation", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/eKGgmvTVHDg?si=-sgUgb6F4KJPXA6t"},
    {"name": "Seated Leg Curls", "description": "Machine hamstring curl", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtu.be/Orxowest56U?si=pl5WpzgeZj8XCP6F"},
    {"name": "Calf Raises", "description": "Standing calf raise", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtu.be/eMTy3qylqnE?si=WiGV-hie5M9X-TF0"}
]

def seed_exercises():
    db = SessionLocal()
    for data in exercise_data:
        if not db.query(Exercise).filter_by(name=data["name"]).first():
            db.add(Exercise(**data))
    db.commit()
    db.close()
    print("Seeded all exercises.")

if __name__ == "__main__":
    seed_exercises()
