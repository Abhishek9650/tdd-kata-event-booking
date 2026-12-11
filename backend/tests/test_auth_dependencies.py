
from app.api.dependencies import get_auth_service
from app.db.user_repository import MongoUserRepository
from app.services.auth_service import AuthService


class FakeDatabase:

    def __getitem__(self, collection_name):
        assert collection_name == "users"
        return FakeCollection()


class FakeCollection:

    def create_index(self, field, unique=False):
        assert field == "email"
        assert unique is True


def test_get_auth_service_uses_mongodb_repository(monkeypatch):
    import app.api.dependencies as dependencies

    monkeypatch.setattr(
        dependencies,
        "get_database",
        lambda: FakeDatabase()
    )

    service = get_auth_service()

    assert isinstance(service, AuthService)
    assert isinstance(service.user_repository, MongoUserRepository)
