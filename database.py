from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#Datatabase address
DATABASE_URL = "postgresql+psycopg2://postgres:pass@localhost:5433/library"
#2 The engine: connection to postgressql
engine = create_engine(DATABASE_URL)

#3 A session facttory 

SessionLocal = sessionmaker(bind=engine)

# base class for tables
Base = declarative_base()


def get_db():
    db = SessionLocal()    
    try:
        yield db           
    finally:
        db.close()         