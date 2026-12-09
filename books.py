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
def get_books():
    return books

#get method using parameters

@router.get("/books/{book_id}")
def get_book(book_id:int):
    if book_id not in books:
        raise HTTPException(status_code=404,detail="Book not found")
    return books[book_id]

#post method 

@router.post("/books")
def add_book(book:Book,_=Depends(check_admin)):
    new_id = len(books)+1
    books[new_id] = {"title":book.title, "author":book.author}
    return {"message":"Book added","id":new_id}



#put method 

@router.put("/books/{book_id}")
def update_book(book_id:int,book:Book,_=Depends(check_admin)):
    if book_id not in books:
        raise HTTPException(status_code=404,detail="Book not found")
    books[new_id] = {"title":book.title,"author":book.author}
    return {"message": "Book updated", "book": books[book_id]}

    

            
#delete method 
@router.delete("/books/{book_id}")
def delete_order(book_id : int,_=Depends(check_admin)):
     if book_id not in books:
        raise HTTPException(status_code = 404, detail = "book not found")
     del books[book_id]
     return {"message":"book deleted"}
    




    