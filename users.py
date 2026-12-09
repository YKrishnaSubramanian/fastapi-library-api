from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, EmailStr
from dependencies import check_admin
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
def get_user(_=Depends(check_admin)):
    return users
#get with path para
@router.get("/users/{user_id}")
def get_users(user_id :int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]
# post method
@router.post("/users")
def add_user(user:Users):
    new_id = len(users) + 1
    users[new_id] = {"username":user.username,"email":user.email,"age":user.age}
    return {"message":"user added","id":new_id}
#put method 
@router.put("/users/{user_id}")
def update_user(user:Users,user_id :int,_=Depends(check_admin)):
    if user_id not in users:
        raise HTTPException(status_code = 404, detail = "id not found")
    users[user_id] = {"username":user.username,"email":user.email,"age":user.age}
    return {"message":"user updated", "user" :users[user_id]}


#delete method 
@router.delete("/users/{user_id}")
def delete_user(user_id :int,_=Depends(check_admin)):
    if user_id not in users:
        raise HTTPException(status_code =404, detail ="user not found")
    del users[user_id]
    return {"message": "User deleted"}
    