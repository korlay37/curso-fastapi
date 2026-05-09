from fastapi.testclient import TestClient
from intermedio import app

client = TestClient(app)

def test_get_user():
    response = client.get("/users/1", headers={"X-Token":"misupertoken"})
    assert response.status_code == 200
    assert response.json() == {
        "id":"1", 
        "username":"user1", 
        "email":"user1@example.com",
    }

def test_get_user_bad_token():
    response = client.get("/users/1", headers={"X-Token": "dameacceso"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid token"}

def test_get_non_existent_user():
    response = client.get("/users/3", headers={"X-Token": "misupertoken"})
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user():
    response = client.post(
        "/users/", 
        headers={"X-Token": "misupertoken"},
        json={"id": "3", "username": "user3", "email": "user3@example.com"}
    )
    assert response.status_code == 200
    assert response.json() == {
        "id": "3", "username": "user3", "email": "user3@example.com"
    }

def test_create_user_bad_token():
    response = client.post(
        "/users/", 
        headers={"X-Token": "estanoeslatoken"},
        json={"id": "4", "username": "user4", "email": "user4@example.com"}
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid token"}

def test_create_existing_user():
    response = client.post(
        "/users/", 
        headers={"X-Token": "misupertoken"},
        json={"id": "1", "username": "user1", "email": "user1@example.com"}
    )

    assert response.status_code == 409
    assert response.json() == {"detail": "User already exists"}
