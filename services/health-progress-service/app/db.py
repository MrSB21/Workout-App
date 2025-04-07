from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Health(Base):
    __tablename__ = "health"
    user_id = Column(String, primary_key=True, index=True)
    height = Column(Float)
    weight = Column(Float)
    bmi = Column(Float)

class Progress(Base):
    __tablename__ = "progress"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, ForeignKey("health.user_id"))
    weight = Column(Float)
    datetime = Column(DateTime, default=datetime.utcnow)
