
from fastapi.testclient import TestClient
from fastapi import FastAPI

from app.api.routes.auth_routes import router
from app.api.dependencies import get_auth_service


class FakeAuthService:

    def register_user(self, name, email, password):
        return {"name": name, "email": email.lower()}

    def login_user(self, email, password):
        return {
            "name": "Kunal",
            "email": email.lower(),
            "access_token": "fake-token",
            "token_type": "bearer"
        }


app = FastAPI()
app.include_router(router, prefix="/api/auth")
app.dependency_overrides[get_auth_service] = FakeAuthService

client = TestClient(app)


def test_register_user():
    response = client.post("/api/auth/register", json={
        "name": "Kunal",
        "email": "kunal@example.com",
        "password": "password123"
    })

    assert response.status_code == 201
    assert response.json()["email"] == "kunal@example.com"


def test_login_user():
    response = client.post("/api/auth/login", json={
        "email": "kunal@example.com",
        "password": "password123"
    })

    assert response.status_code == 200
    assert response.json()["access_token"] == "fake-token"
