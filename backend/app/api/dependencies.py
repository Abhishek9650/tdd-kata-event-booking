
from app.db.mongo import get_database
from app.db.user_repository import MongoUserRepository
from app.services.auth_service import AuthService


def get_auth_service():
    database = get_database()

    users_collection = database["users"]

    users_collection.create_index(
        "email",
        unique=True
    )

    user_repository = MongoUserRepository(users_collection)

    return AuthService(user_repository)
