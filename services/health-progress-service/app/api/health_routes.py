from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Health
from app.schemas import HealthIn, HealthOut
from app.utils import calculate_bmi  # If utils is created

router = APIRouter(prefix="/api/v1/health", tags=["health"])

# Create a new health profile for a user
@router.post("/health", response_model=HealthOut, status_code=201)
def create_health(data: HealthIn, db: Session = Depends(get_db)):
    if db.query(Health).filter(Health.user_id == data.user_id).first():
        raise HTTPException(status_code=400, detail="Health record already exists.")
    
    bmi = calculate_bmi(data.weight, data.height)
    record = Health(user_id=data.user_id, height=data.height, weight=data.weight, bmi=bmi)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

# Get a user's health data by user_id
@router.get("/health/{user_id}", response_model=HealthOut)
def get_health(user_id: str, db: Session = Depends(get_db)):
    record = db.query(Health).filter(Health.user_id == user_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Health record not found.")
    return record

# Update height, weight, and recalculate BMI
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
