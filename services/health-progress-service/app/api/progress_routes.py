from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Progress
from app.schemas import ProgressIn, ProgressOut
from typing import List

router = APIRouter()

@router.post("/progress", status_code=201)
def log_progress(data: ProgressIn, db: Session = Depends(get_db)):
    progress = Progress(user_id=data.user_id, weight=data.weight)
    db.add(progress)
    db.commit()
    return {"message": "Progress logged"}

@router.get("/progress/{user_id}", response_model=List[ProgressOut])
def get_progress(user_id: str, db: Session = Depends(get_db)):
    return db.query(Progress).filter(Progress.user_id == user_id).order_by(Progress.datetime).all()
