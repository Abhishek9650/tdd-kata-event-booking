
import pytest
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from app.api.dependencies import get_current_user, require_admin


class FakeAuthService:
    def __init__(self, user):
        self.user = user

    def get_current_user(self, token):
        if token == "valid-token":
            return self.user

        raise ValueError("Invalid or expired token")


def test_regular_user_is_denied_admin_access():
    user = {
        "name": "Abhishek",
        "email": "user@example.com",
        "role": "user"
    }

    with pytest.raises(HTTPException) as error:
        require_admin(current_user=user)

    assert error.value.status_code == 403


def test_admin_user_is_allowed():
    user = {
        "name": "Admin",
        "email": "admin@example.com",
        "role": "admin"
    }

    result = require_admin(current_user=user)

    assert result["role"] == "admin"


def test_get_current_user_accepts_valid_token():
    user = {
        "name": "Abhishek",
        "email": "user@example.com",
        "role": "user"
    }

    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="valid-token"
    )

    result = get_current_user(
        credentials=credentials,
        auth_service=FakeAuthService(user)
    )

    assert result["email"] == "user@example.com"
    assert result["role"] == "user"


def test_get_current_user_rejects_invalid_token():
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="invalid-token"
    )

    with pytest.raises(HTTPException) as error:
        get_current_user(
            credentials=credentials,
            auth_service=FakeAuthService(None)
        )

    assert error.value.status_code == 401
