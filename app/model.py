from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class user(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    roll_no = Column(Integer, unique=True, index=True)
 