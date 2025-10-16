from fastapi import FastAPI, HTTPException
from typing import List
from app.model import user
from app.schema import UserCreate, UserResponse, Base, engine, SessionLocal

app = FastAPI()

#create all tables
Base.metadata.create_all(bind=engine)
#create session
db = SessionLocal()

@app.post('/create_user' , response_model=UserResponse)
def create_user(user_data: UserCreate):
    db_user = user(name=user_data.name, roll_no=user_data.roll_no)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
    
@app.get('/users' , response_model=List[UserResponse])
def get_all_users():
    get_users = db.query(user).all()
    return get_users

@app.get('/user/{user_id}' , response_model=UserResponse)
async def get_user(user_id: int):
    user_obj = db.query(user).filter(user.id == user_id).first()
    if not user_obj:
        raise HTTPException(status_code=404, detail="User not found")
    return user_obj

@app.put('/update_user/{user_id}', response_model=UserResponse)
async def update_user(user_id: int, user_data: UserCreate):
    user_obj = db.query(user).filter(user.id == user_id).first()
    if not user_obj:
        raise HTTPException(status_code=404, detail="User not found")
    user_obj.name = user_data.name
    user_obj.roll_no = user_data.roll_no
    db.commit()
    db.refresh(user_obj)
    return user_obj

@app.delete('/delete_user/{user_id}', response_model=UserResponse)
async def delete_user(user_id: int):
    user_obj = db.query(user).filter(user.id == user_id).first()
    if not user_obj:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user_obj)
    db.commit()
    return user_obj