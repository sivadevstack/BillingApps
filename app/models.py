from pydantic import BaseModel, field_validator
from typing import Optional


# ─────────────────────────────────────────────
#  REQUEST MODELS  (incoming data from client)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Model for creating a new user."""
    username: str
    password: str

    @field_validator("username")
    @classmethod
    def username_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Username must not be empty")
        if len(v) < 3:
            raise ValueError("Username must be at least 3 characters")
        return v.strip()

    @field_validator("password")
    @classmethod
    def password_must_be_strong(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters")
        return v


class UserUpdate(BaseModel):
    """Model for updating an existing user."""
    username: Optional[str] = None
    password: Optional[str] = None


# ─────────────────────────────────────────────
#  RESPONSE MODELS  (data returned to client)
# ─────────────────────────────────────────────

class UserResponse(BaseModel):
    """Model for returning user data — never exposes password."""
    userid: int
    username: str

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Generic message response."""
    message: str
