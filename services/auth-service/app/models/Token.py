from pydantic import BaseModel
from sqlalchemy import Column, String, ForeignKey

class Token(BaseModel):
    __tablename__ = 'tokens'

    user_id = Column(String, ForeignKey= True)
    refresh_token = Column(String, nullable=False)