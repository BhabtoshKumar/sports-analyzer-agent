"""
User preferences model for personalization.

This module defines the UserPreference model that stores user's sports
domain preferences (e.g., Football, NBA) and specific teams/leagues.
"""

from sqlalchemy import Column, Integer, String, JSON, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class UserPreference(Base):
    """
    User preferences model for storing personalized sports news preferences.
    
    Attributes:
        id: Primary key identifier
        user_id: Foreign key to users table
        sports_domains: JSON array of selected sports (e.g., ["Football", "NBA", "NFL"])
        teams: JSON array of specific teams (e.g., ["Manchester United", "Lakers"])
        leagues: JSON array of specific leagues (e.g., ["Premier League", "La Liga"])
        user: Relationship to User model
    """
    
    __tablename__ = "user_preferences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    
    # JSON fields for flexible preference storage
    sports_domains = Column(JSON, default=list, nullable=False)
    teams = Column(JSON, default=list, nullable=False)
    leagues = Column(JSON, default=list, nullable=False)
    
    # Relationship
    user = relationship("User", back_populates="preferences")
    
    def __repr__(self) -> str:
        """String representation of UserPreference instance."""
        return (
            f"<UserPreference(id={self.id}, user_id={self.user_id}, "
            f"domains={self.sports_domains})>"
        )

