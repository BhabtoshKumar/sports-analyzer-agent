"""
Database models for the Sports Summarizer Agent.

This module exports all SQLAlchemy models for use throughout the application.
Models follow the single responsibility principle with clear separation of concerns.
"""

from app.models.user import User
from app.models.user_preference import UserPreference
from app.models.news_article import NewsArticle
from app.models.newsletter import Newsletter

__all__ = ["User", "UserPreference", "NewsArticle", "Newsletter"]

