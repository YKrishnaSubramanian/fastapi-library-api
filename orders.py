from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from models import OrderDB
from pydantic import BaseModel
from dependencies import check_admin
from sqlalchemy.orm import Session
router = APIRouter()
orders = {
    1: {"book_id": 1, "quantity": 2},
    2: {"book_id": 3, "quantity": 1},
}

#gateway data shape and check
class Order(BaseModel):
    book_id : int
    quantity : int

#get method 
@router.get("/orders")
def get_orders(db:Session = Depends(get_db),_=Depends(check_admin)):
    return db.query(OrderDB).all()

#get method with parameters
@router.get("/orders/{order_id}")
def get_order(order_id : int,db:Session = Depends(get_db), _=Depends(check_admin)):
    order = db.query(OrderDB).filter(OrderDB.id == order_id).first()
    if order is None:
        raise HTTPException(status_code = 404, detail = "order not found")
    return order

#post method 
@router.post("/orders")
def add_order(order:Order,_=Depends(check_admin),db:Session = Depends(get_db)):
    new_order = OrderDB(book_id = order.book_id,quantity=order.quantity)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return {"message": "order added","id":new_order.id}

#delete method 
@router.delete("/orders/{order_id}")
def delete_order(order_id : int,_=Depends(check_admin),db:Session = Depends(get_db)):
    exisisting = db.query(OrderDB).filter(OrderDB.id == order_id).first()
    if exisisting is None:
        raise HTTPException(status_code = 404, detail = "order not found")
    db.delete(exisisting)
    db.commit()
    return {"message":"order deleted"}
    