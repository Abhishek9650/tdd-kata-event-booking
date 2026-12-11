
import pytest

from app.db.user_Repository import MongoUserRepository


class FakeCollection:

    def __init__(self):
        self.users = []

    def find_one(self, query):
        for user in self.users:
            if user["email"] == query["email"]:
                return user
        return None

    def insert_one(self, user):
        self.users.append(user)


@pytest.fixture
def repository():
    collection = FakeCollection()
    return MongoUserRepository(collection)


def test_find_by_email_returns_user(repository):
    repository.collection.users.append({
        "name": "Kunal",
        "email": "kunal@example.com",
        "hashed_password": "hashed_password"
    })

    user = repository.find_by_email("kunal@example.com")

    assert user["name"] == "Kunal"


def test_find_by_email_returns_none_when_user_not_found(repository):
    user = repository.find_by_email("unknown@example.com")

    assert user is None


def test_create_saves_user(repository):
    user_data = {
        "name": "Kunal",
        "email": "kunal@example.com",
        "hashed_password": "hashed_password"
    }

    created_user = repository.create(user_data)

    assert created_user["email"] == "kunal@example.com"
    assert len(repository.collection.users) == 1
