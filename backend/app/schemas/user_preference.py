"""
Pydantic schemas for user preferences.

These schemas define the structure of user preference data for
personalization features.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class UserPreferenceBase(BaseModel):
    """Base preference schema."""
    sports_domains: List[str] = Field(default_factory=list, description="List of sports domains (e.g., Football, NBA)")
    teams: List[str] = Field(default_factory=list, description="List of favorite teams")
    leagues: List[str] = Field(default_factory=list, description="List of favorite leagues")


class UserPreferenceCreate(UserPreferenceBase):
    """Schema for creating user preferences."""
    pass


class UserPreferenceUpdate(UserPreferenceBase):
    """Schema for updating user preferences."""
    pass


class UserPreferenceResponse(UserPreferenceBase):
    """Schema for user preference response."""
    id: int
    user_id: int
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
    
    @classmethod
    def from_attributes(cls, obj):
        """Create instance from SQLAlchemy model attributes."""
        return cls.model_validate(obj)

