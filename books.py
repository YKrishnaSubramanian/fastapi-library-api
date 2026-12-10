from sqlalchemy.orm import Session
from database import get_db
from models import BookDB

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from dependencies import check_admin
router = APIRouter()
books = {
    1: {"title": "Atomic Habits", "author": "James Clear"},
    2: {"title": "Deep Work", "author": "Cal Newport"},
    3: {"title": "Python Crash Course", "author": "Eric Matthes"},
}

# creating gateway pydantic 
class Book(BaseModel):
    title : str
    author : str

#get method
@router.get("/books")
def get_books(db:Session = Depends(get_db)):
    return db.query(BookDB).all()

#get method using parameters

@router.get("/books/{book_id}")
def get_book(book_id:int,db:Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if book is None:
        raise HTTPException(status_code=404,detail="Book not found")
    return book

#post method 

@router.post("/books")
def add_book(book:Book,db:Session=Depends(get_db),_=Depends(check_admin)):
    new_book = BookDB(title=book.title,author=book.author)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return {"message":"Book added","id":new_book.id}



#put method 

@router.put("/books/{book_id}")
def update_book(book_id:int,book:Book,_=Depends(check_admin),db:Session = Depends(get_db)):
    exisisting = db.query(BookDB).filter(BookDB.id == book_id).first()
    if exisitng is None:
        raise HTTPException(status_code=404,detail="Book not found")
    exisisting.title = book.title
    exisisting.author = book.author
    db.commit()
    return {"message":"Book updated"}

    

            
#delete method 
@router.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db), _=Depends(check_admin)):
    existing = db.query(BookDB).filter(BookDB.id == book_id).first()  # Find
    if existing is None:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(existing)                                                # Remove
    db.commit()                                                        # Save
    return {"message": "Book deleted"}
    




    