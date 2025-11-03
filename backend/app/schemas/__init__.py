"""
Pydantic schemas package.

Exports all schemas for use throughout the application.
"""

from app.schemas.user import (
    UserBase,
    UserCreate,
    UserResponse,
    Token,
    TokenData,
    LoginRequest
)
from app.schemas.user_preference import (
    UserPreferenceBase,
    UserPreferenceCreate,
    UserPreferenceUpdate,
    UserPreferenceResponse
)

__all__ = [
    "UserBase",
    "UserCreate",
    "UserResponse",
    "Token",
    "TokenData",
    "LoginRequest",
    "UserPreferenceBase",
    "UserPreferenceCreate",
    "UserPreferenceUpdate",
    "UserPreferenceResponse",
]

