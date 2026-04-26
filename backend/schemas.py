from pydantic import BaseModel, EmailStr
from typing import Optional
from models import UserRole

# ----------------
# User Schemas
# ----------------
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: UserRole

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: UserRole
    is_verified: bool

    class Config:
        from_attributes = True

# ----------------
# Token Schemas
# ----------------
class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse
