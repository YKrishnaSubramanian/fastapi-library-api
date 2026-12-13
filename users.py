from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, EmailStr
from dependencies import check_admin
from models import UserDB
from database import get_db
from sqlalchemy.orm import Session
router = APIRouter()

users = users = {
    1: {"username": "yogi", "email": "yogi@gmail.com", "age": 24},
    2: {"username": "ravi", "email": "ravi@gmail.com", "age": 30},
}
# pydantic data check 
class Users(BaseModel):
    username: str =Field(min_length = 3, max_length = 30)
    email : EmailStr
    age : int | None = Field(default=None, ge =0, le=120)

#get method
@router.get("/users")
def get_user(db:Session = Depends(get_db),_=Depends(check_admin)):
    return db.query(UserDB).all()
    
#get with path para
@router.get("/users/{user_id}")
def get_users(user_id :int,db:Session = Depends(get_db)):
    user = db.query(UserDB).filter(UserDB.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user
    
# post method
@router.post("/users")
def add_user(user:Users,db:Session = Depends(get_db)):
    new_user = UserDB(username =user.username,email=user.email,age=user.age)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message":"user added","id":new_user.id}
    
#put method 
@router.put("/users/{user_id}")
def update_user(user:Users,user_id :int,_=Depends(check_admin),db:Session = Depends(get_db)):
    exsisting = db.query(UserDB).filter(UserDB.id == user_id).first()
    if exsisting is None:
        raise HTTPException(status_code = 404, detail = "id not found")
    exsisting.username = user.username
    exsisting.email = user.email
    exsisting.age = user.age
    db.commit()
    return {"message":"user updated"}


#delete method 
@router.delete("/users/{user_id}")
def delete_user(user_id :int,_=Depends(check_admin),db:Session = Depends(get_db)):
    exsisting = db.query(UserDB).filter(UserDB.id == user_id).first()
    if exsisting is None:
        raise HTTPException(status_code =404, detail ="user not found")
    db.delete(exsisting)
    db.commit()
    return {"message":"User deleted"}
    