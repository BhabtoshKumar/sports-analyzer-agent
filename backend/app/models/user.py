"""
User model for authentication and user management.

This module defines the User database model following the single responsibility
principle by handling only user-related data.
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class User(Base):
    """
    User model representing registered users of the application.
    
    Attributes:
        id: Primary key identifier
        email: Unique email address
        password_hash: Hashed password (bcrypt)
        is_active: Whether the user account is active
        created_at: Timestamp of account creation
        preferences: Relationship to user preferences
        newsletters: Relationship to generated newsletters
    """
    
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    preferences = relationship(
        "UserPreference",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )
    newsletters = relationship(
        "Newsletter",
        back_populates="user",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        """String representation of User instance."""
        return f"<User(id={self.id}, email='{self.email}', is_active={self.is_active})>"

