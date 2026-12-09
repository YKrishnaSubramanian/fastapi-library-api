from fastapi import HTTPException
def check_admin(role:str):
    if role != "admin":
        raise HTTPException(status_code = 403,detail="only admin can access")
