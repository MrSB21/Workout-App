from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
from app.db import get_db
from app.models import Progress, Health
from app.schemas import ProgressIn, ProgressOut

router = APIRouter(prefix="/api/v1/health", tags=["progress"])


# Add a new progress entry (like weight or calories)
@router.post("/progress", status_code=201)
def log_progress(data: ProgressIn, db: Session = Depends(get_db)):
    # Check if user health record exists
    if not db.query(Health).filter(Health.user_id == data.user_id).first():
        raise HTTPException(status_code=404, detail="User health profile not found.")

    # Create progress entry
    progress = Progress(
        user_id=data.user_id,
        type=data.type,
        value=data.value,
        unit=data.unit,
        datetime=datetime.utcnow()
    )
    db.add(progress)
    db.commit()
    return {"message": f"{data.type.value.capitalize()} progress logged"}


# Get progress logs for a user, can filter by type like 'weight'
@router.get("/progress/{user_id}", response_model=List[ProgressOut])
def get_progress(user_id: str, type: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Progress).filter(Progress.user_id == user_id)
    if type:
        query = query.filter(Progress.type == type)
    return query.order_by(Progress.datetime).all()


# Get the latest BMI for a user
@router.get("/bmi/{user_id}")
def get_latest_bmi(user_id: str, db: Session = Depends(get_db)):
    record = db.query(Health).filter(Health.user_id == user_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Health record not found")
    return {
        "bmi": record.bmi,
        "height": record.height,
        "weight": record.weight,
        "updated_at": record.updated_at,
    }


# Returns progress data (like weight over time) for graphing
@router.get("/progress/graph-data/{user_id}")
def get_graph_data(user_id: str, type: str = "weight", db: Session = Depends(get_db)):
    records = db.query(Progress).filter(
        Progress.user_id == user_id,
        Progress.type == type
    ).order_by(Progress.datetime).all()

    if not records:
        raise HTTPException(status_code=404, detail="No progress data found")

    # Format the timestamps and values for chart
    labels = [r.datetime.isoformat() for r in records]
    values = [r.value for r in records]

    return {
        "type": type,
        "data": {
            "labels": labels,
            "values": values,
            "unit": records[0].unit if records[0].unit else ""
        }
    }
