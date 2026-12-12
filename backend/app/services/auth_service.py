
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from jose import jwt

from app.core.security import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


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
            "hashed_password": hashed_password,
            "role": "user"
        }

        created_user = self.user_repository.create(user_data)

        return {
            "name": created_user["name"],
            "email": created_user["email"]
        }

    def _create_access_token(self, email):
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

        payload = {
            "sub": email,
            "exp": expire
        }

        return jwt.encode(
            payload,
            SECRET_KEY,
            algorithm=ALGORITHM
        )

    def login_user(self, email, password):
        email = email.strip().lower()

        user = self.user_repository.find_by_email(email)

        if not user or not self._verify_password(
            password,
            user["hashed_password"]
        ):
            raise ValueError("Invalid email or password")

        access_token = self._create_access_token(user["email"])

        return {
            "name": user["name"],
            "email": user["email"],
            "access_token": access_token,
            "token_type": "bearer"
        }

    def get_current_user(self, token):
        try:
            payload = jwt.decode(
                token,
                SECRET_KEY,
                algorithms=[ALGORITHM]
            )

            email = payload.get("sub")

            if not email:
                raise ValueError("Invalid or expired token")

            user = self.user_repository.find_by_email(email)

            if not user:
                raise ValueError("Invalid or expired token")

            return {
                "name": user["name"],
                "email": user["email"],
                "role": user.get("role", "user")
            }

        except Exception:
            raise ValueError("Invalid or expired token")
