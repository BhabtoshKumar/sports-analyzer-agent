"""
Newsletter model for storing generated newsletters.

This module defines the Newsletter model that stores AI-generated newsletters
for each user, including delivery status and timestamps.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Newsletter(Base):
    """
    Newsletter model for storing generated personalized newsletters.
    
    Attributes:
        id: Primary key identifier
        user_id: Foreign key to users table
        content: Generated newsletter content (HTML or Markdown)
        period_type: "daily" or "weekly"
        generated_at: Timestamp when newsletter was generated
        sent_at: Timestamp when newsletter was sent (null if not sent)
        is_sent: Boolean flag indicating if newsletter was sent
        user: Relationship to User model
    """
    
    __tablename__ = "newsletters"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    content = Column(Text, nullable=False)
    period_type = Column(String, nullable=False)  # "daily" or "weekly"
    generated_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    sent_at = Column(DateTime, nullable=True)
    is_sent = Column(Boolean, default=False, nullable=False)
    
    # Relationship
    user = relationship("User", back_populates="newsletters")
    
    def __repr__(self) -> str:
        """String representation of Newsletter instance."""
        return (
            f"<Newsletter(id={self.id}, user_id={self.user_id}, "
            f"period_type='{self.period_type}', is_sent={self.is_sent})>"
        )

