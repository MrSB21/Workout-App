from sqlalchemy import Column, String
from app.db import Base

class Token(Base):
    __tablename__ = 'tokens'

    user_id = Column(String, primary_key=True, index=True)  # Reference to user_id without ForeignKey constraint
    refresh_token = Column(String, nullable=False)
