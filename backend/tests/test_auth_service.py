import pytest
from app.services.auth_service import AuthService
from jose import jwt
from app.core.security import SECRET_KEY, ALGORITHM

class FakeUserRepository:
    """A temporary repository for testing registration logic."""

    def __init__(self):
        self.users = {}

    def find_by_email(self, email):
        return self.users.get(email)

    def create(self, user_data):
        self.users[user_data["email"]] = user_data
        return user_data


@pytest.fixture
def auth_service():
    repository = FakeUserRepository()
    return AuthService(user_repository=repository)


def test_register_user_successfully(auth_service):
    user = auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    assert user["name"] == "Abhishek"
    assert user["email"] == "abhishek@example.com"
    assert "password" not in user


def test_duplicate_email_registration_fails(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    with pytest.raises(ValueError, match="already registered"):
        auth_service.register_user(
            name="Another User",
            email="abhishek@example.com",
            password="AnotherPassword123"
        )


def test_password_is_hashed(auth_service):
    user = auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    stored_user = auth_service.user_repository.find_by_email(
        "abhishek@example.com"
    )

    assert stored_user["hashed_password"] != "StrongPassword123"


def test_registration_rejects_empty_name(auth_service):
    with pytest.raises(ValueError, match="Name is required"):
        auth_service.register_user(
            name="",
            email="test@example.com",
            password="StrongPassword123"
        )


def test_registration_rejects_invalid_email(auth_service):
    with pytest.raises(ValueError, match="Invalid email"):
        auth_service.register_user(
            name="Abhishek",
            email="invalid-email",
            password="StrongPassword123"
        )


def test_registration_rejects_short_password(auth_service):
    with pytest.raises(ValueError, match="at least 8 characters"):
        auth_service.register_user(
            name="Abhishek",
            email="test@example.com",
            password="123"
        )


def test_login_successfully(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    user = auth_service.login_user(
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    assert user["email"] == "abhishek@example.com"
    assert user["name"] == "Abhishek"


def test_login_fails_with_wrong_password(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    with pytest.raises(ValueError, match="Invalid email or password"):
        auth_service.login_user(
            email="abhishek@example.com",
            password="WrongPassword123"
        )


def test_login_fails_with_unregistered_email(auth_service):
    with pytest.raises(ValueError, match="Invalid email or password"):
        auth_service.login_user(
            email="unknown@example.com",
            password="StrongPassword123"
        )


def test_login_returns_jwt_access_token(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    result = auth_service.login_user(
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    assert "access_token" in result
    assert result["token_type"] == "bearer"


def test_jwt_contains_user_identity_and_expiration(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    result = auth_service.login_user(
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    token = result["access_token"]

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    assert payload["sub"] == "abhishek@example.com"
    assert "exp" in payload


from datetime import datetime, timedelta, timezone


def test_get_current_user_with_valid_token(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    result = auth_service.login_user(
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    user = auth_service.get_current_user(result["access_token"])

    assert user["email"] == "abhishek@example.com"
    assert user["name"] == "Abhishek"


def test_get_current_user_rejects_invalid_token(auth_service):
    with pytest.raises(ValueError, match="Invalid or expired token"):
        auth_service.get_current_user("invalid.token.value")


def test_get_current_user_rejects_expired_token(auth_service):
    expired_payload = {
        "sub": "abhishek@example.com",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=1)
    }

    expired_token = jwt.encode(
        expired_payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    with pytest.raises(ValueError, match="Invalid or expired token"):
        auth_service.get_current_user(expired_token)


def test_new_user_gets_regular_user_role(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    stored_user = auth_service.user_repository.find_by_email(
        "abhishek@example.com"
    )

    assert stored_user["role"] == "user"


def test_get_current_user_returns_role(auth_service):
    auth_service.register_user(
        name="Abhishek",
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    result = auth_service.login_user(
        email="abhishek@example.com",
        password="StrongPassword123"
    )

    user = auth_service.get_current_user(result["access_token"])

    assert user["role"] == "user"
