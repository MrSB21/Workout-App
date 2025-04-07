from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Health, Progress
from app.schemas import HealthIn, HealthOut, ProgressIn, ProgressOut
from typing import List

router = APIRouter()

def calculate_bmi(weight: float, height: float) -> float:
    height_m = height / 100
    return round(weight / (height_m ** 2), 1)

@router.post("/health", response_model=HealthOut)
def create_health(data: HealthIn, db: Session = Depends(get_db)):
    if db.query(Health).filter(Health.user_id == data.user_id).first():
        raise HTTPException(status_code=400, detail="Health record already exists.")
    bmi = calculate_bmi(data.weight, data.height)
    record = Health(user_id=data.user_id, height=data.height, weight=data.weight, bmi=bmi)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

@router.get("/health/{user_id}", response_model=HealthOut)
def get_health(user_id: str, db: Session = Depends(get_db)):
    record = db.query(Health).filter(Health.user_id == user_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Health record not found.")
    return record

@router.put("/health/{user_id}", response_model=HealthOut)
def update_health(user_id: str, data: HealthIn, db: Session = Depends(get_db)):
    record = db.query(Health).filter(Health.user_id == user_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Health record not found.")
    record.height = data.height
    record.weight = data.weight
    record.bmi = calculate_bmi(data.weight, data.height)
    db.commit()
    db.refresh(record)
    return record

@router.post("/progress")
def log_progress(data: ProgressIn, db: Session = Depends(get_db)):
    progress = Progress(user_id=data.user_id, weight=data.weight)
    db.add(progress)
    db.commit()
    return {"message": "Progress logged"}

@router.get("/progress/{user_id}", response_model=List[ProgressOut])
def get_progress(user_id: str, db: Session = Depends(get_db)):
    return db.query(Progress).filter(Progress.user_id == user_id).order_by(Progress.datetime).all()
