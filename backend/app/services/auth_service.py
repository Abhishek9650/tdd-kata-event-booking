
import hashlib
import secrets


class AuthService:

    def __init__(self, user_repository):
        self.user_repository = user_repository

    def _hash_password(self, password):
        salt = secrets.token_bytes(16)

        hashed_password = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            600000
        )

        return f"{salt.hex()}:{hashed_password.hex()}"

    def _verify_password(self, password, stored_hash):
        salt_hex, hash_hex = stored_hash.split(":")
        salt = bytes.fromhex(salt_hex)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            600000
        )

        return secrets.compare_digest(
            new_hash.hex(),
            hash_hex
        )

    def register_user(self, name, email, password):
        email = email.strip().lower()

        if not name or not name.strip():
            raise ValueError("Name is required")

        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Invalid email")

        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters")

        existing_user = self.user_repository.find_by_email(email)

        if existing_user:
            raise ValueError("Email already registered")

        hashed_password = self._hash_password(password)

        user_data = {
            "name": name,
            "email": email,
            "hashed_password": hashed_password
        }

        created_user = self.user_repository.create(user_data)

        return {
            "name": created_user["name"],
            "email": created_user["email"]
        }

    def login_user(self, email, password):
        email = email.strip().lower()

        user = self.user_repository.find_by_email(email)

        if not user or not self._verify_password(
            password,
            user["hashed_password"]
        ):
            raise ValueError("Invalid email or password")

        return {
            "name": user["name"],
            "email": user["email"]
        }
