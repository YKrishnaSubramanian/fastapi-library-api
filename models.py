from sqlalchemy import Column, Integer, String
from database import Base


class BookDB(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)