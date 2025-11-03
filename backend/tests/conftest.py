"""
Pytest configuration and shared fixtures.

This module provides common fixtures used across all tests, following DRY principles
to avoid repeating setup code.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from typing import Generator

from app.database import Base, get_db
from app.main import app


# Test database URL - uses in-memory SQLite for fast tests
TEST_DATABASE_URL = "sqlite:///./test.db"


@pytest.fixture(scope="function")
def test_db() -> Generator:
    """
    Create a fresh test database for each test function.
    
    Yields:
        Session: Database session for testing
    """
    # Create test engine and session
    test_engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )
    
    # Create all tables
    Base.metadata.create_all(bind=test_engine)
    
    # Get session
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Drop all tables after test
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


@pytest.fixture(scope="function")
def client(test_db: Generator) -> Generator:
    """
    Create a test client for FastAPI endpoints.
    
    Args:
        test_db: Database session fixture
        
    Yields:
        TestClient: FastAPI test client
    """
    def override_get_db():
        try:
            yield test_db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def sample_user_data() -> dict:
    """
    Sample user data for testing.
    
    Returns:
        dict: User registration data
    """
    return {
        "email": "test@example.com",
        "password": "TestPassword123!"
    }


@pytest.fixture
def sample_preferences() -> dict:
    """
    Sample user preferences for testing.
    
    Returns:
        dict: User preferences data
    """
    return {
        "sports_domains": ["Football", "NBA"],
        "teams": ["Manchester United", "Lakers"],
        "leagues": ["Premier League", "NBA"]
    }

