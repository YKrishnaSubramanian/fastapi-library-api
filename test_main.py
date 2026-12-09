from fastapi.testclient import TestClient
from main import app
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
    response = client.get("/api/authors")
    assert response.status_code == 200

def test_get_one_author():
    response = client.get("/api/authors/1")
    assert response.status_code == 200

def test_author_not_found():
    response = client.get("/api/authors/800")
    assert response.status_code == 404
    assert response.json()["detail"] == "Author not founs"