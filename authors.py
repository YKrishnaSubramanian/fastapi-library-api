from fastapi import APIRouter, Depends,HTTPException
from pydantic import BaseModel, Field
from dependencies import check_admin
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
def get_authors():
    return authors


#get method with path parameters

@router.get("/authors/{author_id}")
def get_author(author_id:int):
    if author_id not in authors:
        raise HTTPException(status_code = 404, detail="Author not found")
    return authors[author_id]


#post method 

@router.post("/authors")
def add_author(author:Authors,_=Depends(check_admin)):
    new_id = len(authors) +1
    authors[new_id] = author.model_dump()
    return {"message":"Author has been added","id":new_id}


#put method 

@router.put("/authors/{author_id}")
def update_author(author_id:int,author:Authors,_=Depends(check_admin)):
    if author_id not in authors:
        raise HTTPException(status_code=404,detail="Author id not found ")
    authors[author_id] = author.model_dump()
    return {"message":"Record has been updated","id":author_id}

#delete method 
@router.delete("/authors/{author_id}")
def delete_author(author_id:int,_=Depends(check_admin)):
    if author_id not in authors:
        raise HTTPException(status_code = 404,detail = "Author not found")
    del authors[author_id]
    return {"message":"Author Deleted"}