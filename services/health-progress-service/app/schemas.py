from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

# Using Enum for validation --------
class ProgressType(str, Enum):
    weight = "weight"
    workout = "workout"
    calories = "calories"

# ---------- Health ----------
class HealthIn(BaseModel):
    user_id: str
    height: float
    weight: float

class HealthOut(HealthIn):
    bmi: float
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

# ---------- Progress ----------
class ProgressIn(BaseModel):
    user_id: str
    type: ProgressType      
    value: float
    unit: Optional[str] = None

class ProgressOut(ProgressIn):
    datetime: datetime

    class Config:
        orm_mode = True
