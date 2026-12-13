from sqlalchemy import Column, Integer, String
from database import Base


class BookDB(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)


class OrderDB(Base):
    __tablename__ = 'orders'
    id = Column(Integer,primary_key=True)
    book_id = Column(Integer)
    quantity = Column(Integer)


class UserDB(Base):
    __tablename__ = 'users'
    id = Column(Integer,primary_key=True)
    username = Column(String,unique = True)
    email = Column(String)
    age = Column(Integer)
    hashed_password = Column(String)
    role = Column(String,default = None)


class AuthorDB(Base):
    __tablename__ = "authors"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    country = Column(String)
    birth_year = Column(Integer)