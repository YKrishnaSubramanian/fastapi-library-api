from fastapi import APIRouter , Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from database import get_db
from models import UserDB

router = APIRouter()
password_hash = PasswordHash.recommended()

class RegisterUser(BaseModel):
    username : str
    email : EmailStr
    password:str

@router.post("/register")
def register(user:RegisterUser,db:Session = Depends(get_db)):
    exsisting = db.query(UserDB).filter(UserDB.username == user.username).first()
    if exsisting:
        raise HTTPException(status_code=400, detail="Username already taken")
    new_user = UserDB(
        username=user.username,
        email=user.email,
        hashed_password=password_hash.hash(user.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message":"user registered","id":new_user.id}