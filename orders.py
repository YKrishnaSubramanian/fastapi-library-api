from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from dependencies import check_admin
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
def get_orders(_=Depends(check_admin)):
    return orders

#get method with parameters
@router.get("/orders/{order_id}")
def get_order(order_id : int):
    if order_id not in orders:
        raise HTTPException(status_code = 404, detail = "order not found")
    return orders[order_id]

#post method 
@router.post("/orders")
def add_order(order:Order,_=Depends(check_admin)):
    new_id = len(orders) + 1
    orders[new_id] = {"book_id":order.book_id,"quantity":order.quantity}
    return {"message": "order added","id":new_id}

#delete method 
@router.delete("/orders/{order_id}")
def delete_order(order_id : int,_=Depends(check_admin)):
     if order_id not in orders:
        raise HTTPException(status_code = 404, detail = "order not found")
     del orders[order_id]
     return {"message":"order deleted"}
    