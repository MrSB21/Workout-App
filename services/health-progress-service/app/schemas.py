from pydantic import BaseModel
from datetime import datetime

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
    weight: float

class ProgressOut(BaseModel):
    weight: float
    datetime: datetime

    class Config:
        orm_mode = True
