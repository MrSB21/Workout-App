from pydantic import BaseModel
from datetime import datetime
from typing import List

class HealthIn(BaseModel):
    user_id: str
    height: float
    weight: float

class HealthOut(HealthIn):
    bmi: float

class ProgressIn(BaseModel):
    user_id: str
    weight: float

class ProgressOut(BaseModel):
    weight: float
    datetime: datetime

    class Config:
        orm_mode = True
