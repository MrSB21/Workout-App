from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from datetime import datetime
from app.db import Base

class Health(Base):
    __tablename__ = "health"

    user_id = Column(String, primary_key=True, index=True)
    height = Column(Float, nullable=False)
    weight = Column(Float, nullable=False)
    bmi = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Health(user_id={self.user_id}, bmi={self.bmi})>"

class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("health.user_id"), nullable=False, index=True)
    type = Column(String, nullable=False)  # e.g., 'weight', 'calories', 'workout'
    value = Column(Float, nullable=False)  # Numeric value for the progress type
    unit = Column(String, nullable=True)   # e.g., 'kg', 'kcal', 'minutes'
    datetime = Column(DateTime, default=datetime.utcnow, index=True)
    notes = Column(String, nullable=True)

    def __repr__(self):
        return (
            f"<Progress(user_id={self.user_id}, type={self.type}, value={self.value}, "
            f"unit={self.unit}, datetime={self.datetime})>"
        )
