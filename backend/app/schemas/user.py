"""
Pydantic schemas for user-related API requests and responses.

These schemas define the structure of data for user authentication
and management endpoints, following single responsibility principle.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema with common fields."""
    email: EmailStr


class UserCreate(UserBase):
    """Schema for user registration."""
    password: str = Field(..., min_length=6, description="User password (minimum 6 characters)")


class UserResponse(UserBase):
    """Schema for user data in API responses."""
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
    
    @classmethod
    def from_attributes(cls, obj):
        """Create instance from SQLAlchemy model attributes."""
        return cls.model_validate(obj)


class Token(BaseModel):
    """Schema for authentication token response."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token payload data."""
    email: Optional[str] = None


class LoginRequest(BaseModel):
    """Schema for login request."""
    email: EmailStr
    password: str

