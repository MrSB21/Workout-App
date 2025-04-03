from pydantic import BaseModel
from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Token(Base):
    __tablename__ = 'tokens'

    user_id = Column(String, ForeignKey('users.id'), primary_key=True)
    refresh_token = Column(String, nullable=False)