from fastapi.testclient import TestClient

from app import app


client = TestClient(app)


def test_home_returns_welcome_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Calculator API"}


def test_add():
    response = client.get("/add", params={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"operation": "add", "result": 15}


def test_subtract():
    response = client.get("/subtract", params={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"operation": "subtract", "result": 5}


def test_multiply():
    response = client.get("/multiply", params={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"operation": "multiply", "result": 50}


def test_divide():
    response = client.get("/divide", params={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"operation": "divide", "result": 2}


def test_divide_by_zero():
    response = client.get("/divide", params={"a": 10, "b": 0})

    assert response.status_code == 400
    assert response.json() == {"detail": "Cannot divide by zero"}
