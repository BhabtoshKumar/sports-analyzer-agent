"""
Database initialization script.

This script creates all database tables based on the SQLAlchemy models.
It should be run once to set up the database schema.
"""

import sys
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import Base, engine
from app.models import User, UserPreference, NewsArticle, Newsletter


def init_database() -> None:
    """
    Initialize database by creating all tables.
    
    This function creates all database tables defined in the models.
    It uses SQLAlchemy's create_all() method which is idempotent.
    """
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_database()

