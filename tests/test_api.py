from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "API is running"


def test_get_users():
    response = client.get("/users/")
    assert response.status_code == 200
    assert "data" in response.json()


def test_create_user():
    response = client.post(
        "/users/",
        json={"name": "Charlie Brown", "email": "charlie@example.com"}
    )
    assert response.status_code == 201
    assert response.json()["data"]["name"] == "Charlie Brown"


def test_put_user():
    response = client.put(
        "/users/1",
        json={"name": "Alice Updated", "email": "aliceupdated@example.com"}
    )
    assert response.status_code == 200
    assert response.json()["data"]["name"] == "Alice Updated"


def test_patch_user():
    response = client.patch(
        "/users/2",
        json={"name": "Bob Updated"}
    )
    assert response.status_code == 200
    assert response.json()["data"]["name"] == "Bob Updated"


def test_delete_user():
    response = client.delete("/users/2")
    assert response.status_code == 200


def test_get_one_item():
    response = client.get("/items/1")
    assert response.status_code == 200
    assert response.json()["data"]["name"] == "Laptop"


def test_create_item():
    response = client.post(
        "/items/",
        json={"name": "Mouse", "price": 29.99}
    )
    assert response.status_code == 201
    assert response.json()["data"]["name"] == "Mouse"


def test_put_item():
    response = client.put(
        "/items/1",
        json={"name": "Gaming Laptop", "price": 1499.99, "sold": False}
    )
    assert response.status_code == 200
    assert response.json()["data"]["name"] == "Gaming Laptop"


def test_patch_item():
    response = client.patch(
        "/items/1/mark-sold",
        json={"sold": True}
    )
    assert response.status_code == 200
    assert response.json()["data"]["sold"] is True


def test_delete_item():
    response = client.delete("/items/2")
    assert response.status_code == 200