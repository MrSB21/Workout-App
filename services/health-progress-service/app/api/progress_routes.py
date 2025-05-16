from fastapi import APIRouter, Depends, HTTPException, Query
from datetime import datetime, timedelta
from collections import defaultdict
from typing import Dict, Any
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

# === Constants ===
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

# === Helper: Build base query for Progress ===
def build_progress_query(db: Session, user_id: str, type: Optional[str], start: datetime, end: datetime):
    query = db.query(Progress).filter(
        Progress.user_id == user_id,
        Progress.datetime >= start,
        Progress.datetime <= end
    )
    if type:
        query = query.filter(Progress.type == type)
    return query.all()

# === Helper: Weekly aggregation ===
def get_weekly_data(records: List[Progress]) -> List[Dict[str, Any]]:
    daily = defaultdict(float)
    for record in records:
        day = record.datetime.strftime("%A")
        daily[day] += record.value
    return [{"date": day, "value": daily.get(day, 0)} for day in WEEKDAYS]

# === Helper: Monthly aggregation ===
def get_monthly_data(records: List[Progress]) -> List[Dict[str, Any]]:
    monthly = defaultdict(float)
    for record in records:
        month = record.datetime.strftime("%B")
        monthly[month] += record.value
    return [{"date": month, "value": monthly.get(month, 0)} for month in MONTHS]

# === Helper: Get date ranges ===
def get_week_range():
    today = datetime.utcnow()
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6, hours=23, minutes=59, seconds=59)
    return start, end

def get_year_range():
    now = datetime.utcnow()
    start = datetime(year=now.year, month=1, day=1)
    end = datetime(year=now.year, month=12, day=31, hour=23, minute=59, second=59)
    return start, end

def get_weekly_data_by_max(records: List[Progress]) -> List[Dict[str, Any]]:
    daily = defaultdict(list)
    for record in records:
        day = record.datetime.strftime("%A")
        daily[day].append(record.value)

    return [{"date": day, "value": max(daily[day]) if daily[day] else 0} for day in WEEKDAYS]

def get_monthly_data_by_max(records: List[Progress]) -> List[Dict[str, Any]]:
    monthly = defaultdict(list)
    for record in records:
        month = record.datetime.strftime("%B")
        monthly[month].append(record.value)

    return [{"date": month, "value": max(monthly[month]) if monthly[month] else 0} for month in MONTHS]

# === Main Endpoint ===
@router.get("/progress-base/{user_id}")
def get_all_progress(
    user_id: str,
    type: Optional[str] = Query(None, description="Filter by progress type (e.g., weight, calories)"),
    period: Optional[str] = Query(None, description="Time period filter: 'week' or 'monthly'"),
    db: Session = Depends(get_db)
):
    if period == "week":
        start, end = get_week_range()
        records = build_progress_query(db, user_id, type, start, end)
        return {
            "type": type,
            "period": "week",
            "data": get_weekly_data(records)
        }

    elif period == "monthly":
        start, end = get_year_range()
        records = build_progress_query(db, user_id, type, start, end)
        return {
            "type": type,
            "period": "monthly",
            "data": get_monthly_data(records)
        }

    # Default fallback – all data, unaggregated
    query = db.query(Progress).filter(Progress.user_id == user_id)
    if type:
        query = query.filter(Progress.type == type)

    records = query.order_by(Progress.datetime).all()
    if not records:
        raise HTTPException(status_code=404, detail="No progress data found for this user")
    return records



@router.get("/user-progress/{user_id}")
def get_all_types_progress(
    user_id: str,
    period: str = Query("week", description="Time period: 'week' or 'monthly'"),
    db: Session = Depends(get_db)
):
    # Determine time range
    if period == "week":
        start, end = get_week_range()
        aggregator = get_weekly_data
        aggregator_max = get_weekly_data_by_max
    elif period == "monthly":
        start, end = get_year_range()
        aggregator = get_monthly_data
        aggregator_max = get_monthly_data_by_max
    else:
        raise HTTPException(status_code=400, detail="Unsupported period. Use 'week' or 'monthly'.")

    # Types of progress to return
    progress_types = ["calories", "weight", "workout"]
    results = {}

    for progress_type in progress_types:
        records = build_progress_query(db, user_id, progress_type, start, end)
        if progress_type == "weight":
            results[progress_type] = aggregator_max(records)
        else:
            results[progress_type] = aggregator(records)

    return {
        "user_id": user_id,
        "period": period,
        "data": results
    }