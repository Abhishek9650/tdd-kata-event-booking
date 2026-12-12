
from pymongo.errors import DuplicateKeyError


class MongoUserRepository:

    def __init__(self, collection):
        self.collection = collection

    def find_by_email(self, email):
        return self.collection.find_one({"email": email})

    def create(self, user_data):
        user = user_data.copy()

        try:
            self.collection.insert_one(user)
        except DuplicateKeyError:
            raise ValueError("Email already registered")

        return user
