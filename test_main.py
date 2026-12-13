from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db
from models import BookDB, AuthorDB
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestSessionLocal = sessionmaker(bind=test_engine)

Base.metadata.create_all(bind=test_engine)

def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

db = TestSessionLocal()
db.add_all([
    BookDB(title="Atomic Habits", author="James Clear"),
    BookDB(title="Deep Work", author="Cal Newport"),
    AuthorDB(name="James Clear", country="USA", birth_year=1986),
    AuthorDB(name="Cal Newport", country="USA", birth_year=1982),
])
db.commit()
db.close()

client = TestClient(app)
def test_get_books():
    response = client.get("/api/books")
    assert response.status_code == 200


def test_get_one_book():
    response = client.get("/api/books/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Atomic Habits"


def test_book_not_found():
    response = client.get("/api/books/999")
    assert response.status_code == 404


def test_get_authors():
    response = client.get("/api/authors?role=admin")
    assert response.status_code == 200

def test_get_one_author():
    response = client.get("/api/authors/1?role=admin")
    assert response.status_code == 200

def test_author_not_found():
    response = client.get("/api/authors/800?role=admin")
    assert response.status_code == 404
    assert response.json()["detail"] == "Author not found"