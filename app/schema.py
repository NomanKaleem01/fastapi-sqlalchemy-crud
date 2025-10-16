from pydantic import BaseModel
from app.database import Base, engine, SessionLocal

#user create schema
class UserCreate(BaseModel):
    name: str
    roll_no: int
    
    class Config:
        from_attributes = True

#user response schema
class UserResponse(UserCreate):
    id: int
    name: str
    roll_no: int