"""
News article model for storing scraped sports news.

This module defines the NewsArticle model that stores raw news articles
collected from various sources before processing and summarization.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database import Base


class NewsArticle(Base):
    """
    News article model for storing scraped sports news articles.
    
    Attributes:
        id: Primary key identifier
        title: Article title
        content: Full article content/text
        source_url: Original URL of the article
        domain: Sports domain (e.g., "Football", "NBA", "NFL")
        published_at: Original publication timestamp
        created_at: Timestamp when article was scraped
    """
    
    __tablename__ = "news_articles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    content = Column(Text, nullable=False)
    source_url = Column(String, nullable=False, unique=True)
    domain = Column(String, nullable=False, index=True)
    published_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self) -> str:
        """String representation of NewsArticle instance."""
        return (
            f"<NewsArticle(id={self.id}, title='{self.title[:50]}...', "
            f"domain='{self.domain}')>"
        )

