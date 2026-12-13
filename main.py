import time
from fastapi import FastAPI, Request
import books
import orders
import users
import authors
import auth
app = FastAPI()
app.include_router(books.router,prefix="/api", tags=["Books"])
app.include_router(orders.router,prefix ="/api",tags=["orders"])
app.include_router(users.router, prefix ="/api",tags=["users"])
app.include_router(authors.router, prefix ="/api",tags =["authors"])
app.include_router(auth.router, prefix ="/api",tags = ["auth"])
@app.middleware("http")
async def timer(request:Request,call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    print(f"took{duration:.4f} seconds")
    return response