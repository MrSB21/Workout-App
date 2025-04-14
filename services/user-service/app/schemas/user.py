from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    password: str  # this will already be hashed
    email: EmailStr
    name: str

class UserOut(BaseModel):
    id: str
    username: str
    email: EmailStr
    name: str
    hashed_password: str  # still needed by Auth

    class Config:
        from_attributes = True
