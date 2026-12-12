
from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class UserResponse(BaseModel):
    name: str
    email: EmailStr
    role: str = "user"


class TokenResponse(BaseModel):
    name: str
    email: EmailStr
    access_token: str
    token_type: str = "bearer"
