from fastapi import APIRouter, Depends,HTTPException
from pydantic import BaseModel, Field
from dependencies import check_admin
from models import AuthorDB
from database import get_db
from sqlalchemy.orm import Session
router = APIRouter()

authors = {
    1: {"name": "James Clear", "country": "USA", "birth_year": 1986},
    2: {"name": "Cal Newport", "country": "USA", "birth_year": 1982},
}
# pydantic data validation
class Authors(BaseModel):
    name : str = Field(min_length = 3,max_length = 30)
    country : str
    birth_year: int | None = Field(default=None,le=2005,ge=0)

#get method 
@router.get("/authors")
def get_authors(db:Session = Depends(get_db),_=Depends(check_admin)):
    return db.query(AuthorDB).all()


#get method with path parameters

@router.get("/authors/{author_id}")
def get_author(author_id:int,db:Session = Depends(get_db),_=Depends(check_admin)):
    author = db.query(AuthorDB).filter(AuthorDB.id == author_id).first()
    if author is None:
        raise HTTPException(status_code = 404, detail="Author not found")
    return author


#post method 

@router.post("/authors")
def add_author(author:Authors,_=Depends(check_admin), db:Session = Depends(get_db)):
    new_author = AuthorDB(name = author.name,country=author.country,birth_year=author.birth_year)
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return {"message":"Author has been added","id":new_author.id}


#put method 

@router.put("/authors/{author_id}")
def update_author(author_id:int,author:Authors,_=Depends(check_admin),db:Session = Depends(get_db)):
    exsisting = db.query(AuthorDB).filter(AuthorDB.id == author_id).first()
    if exsisting is None:
        raise HTTPException(status_code=404,detail="Author id not found ")
    existing.name = author.name
    exsisting.country = author.country
    exsisting.birth_year = author.birth_year
    db.commit()
    return {"message":"Record has been updated"}

#delete method 
@router.delete("/authors/{author_id}")
def delete_author(author_id:int,_=Depends(check_admin),db:Session = Depends(get_db)):
    exsisting = db.query(AuthorDB).filter(AuthorDB.id == author_id).first()
    if exsisting is None:
        raise HTTPException(status_code = 404,detail = "Author not found")
    db.delete(exsisting)
    db.commit()
    return {"message":"Author Deleted"}