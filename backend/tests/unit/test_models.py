"""
Unit tests for database models.

Tests cover model creation, relationships, and edge cases.
Following TDD: tests are written first, then models are implemented to pass.
"""

import pytest
from datetime import datetime
from sqlalchemy.exc import IntegrityError

from app.models import User, UserPreference, NewsArticle, Newsletter


class TestUserModel:
    """Test suite for User model."""
    
    def test_create_user(self, test_db):
        """Test creating a user with valid data."""
        user = User(
            email="test@example.com",
            password_hash="hashed_password_123",
            is_active=True
        )
        test_db.add(user)
        test_db.commit()
        
        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.is_active is True
        assert isinstance(user.created_at, datetime)
    
    def test_user_email_unique(self, test_db):
        """Test that email must be unique (edge case)."""
        user1 = User(
            email="duplicate@example.com",
            password_hash="hash1"
        )
        test_db.add(user1)
        test_db.commit()
        
        user2 = User(
            email="duplicate@example.com",
            password_hash="hash2"
        )
        test_db.add(user2)
        
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_user_email_required(self, test_db):
        """Test that email is required (edge case)."""
        user = User(password_hash="hash")
        test_db.add(user)
        
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_user_default_is_active(self, test_db):
        """Test default value for is_active."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        assert user.is_active is True
    
    def test_user_relationship_to_preferences(self, test_db):
        """Test User-Preference relationship."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        preference = UserPreference(
            user=user,
            sports_domains=["Football"],
            teams=["Man Utd"],
            leagues=["Premier League"]
        )
        test_db.add(user)
        test_db.add(preference)
        test_db.commit()
        
        assert user.preferences is not None
        assert user.preferences.sports_domains == ["Football"]
    
    def test_user_cascade_delete_preferences(self, test_db):
        """Test cascade delete of preferences when user is deleted."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        preference = UserPreference(
            user=user,
            sports_domains=["Football"]
        )
        test_db.add(user)
        test_db.add(preference)
        test_db.commit()
        
        user_id = user.id
        pref_id = preference.id
        
        test_db.delete(user)
        test_db.commit()
        
        deleted_pref = test_db.query(UserPreference).filter_by(id=pref_id).first()
        assert deleted_pref is None


class TestUserPreferenceModel:
    """Test suite for UserPreference model."""
    
    def test_create_preference(self, test_db):
        """Test creating user preferences."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        preference = UserPreference(
            user_id=user.id,
            sports_domains=["Football", "NBA"],
            teams=["Man Utd", "Lakers"],
            leagues=["Premier League"]
        )
        test_db.add(preference)
        test_db.commit()
        
        assert preference.id is not None
        assert len(preference.sports_domains) == 2
        assert "Football" in preference.sports_domains
    
    def test_preference_default_empty_lists(self, test_db):
        """Test default empty lists for preference fields."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        preference = UserPreference(user_id=user.id)
        test_db.add(preference)
        test_db.commit()
        
        assert preference.sports_domains == []
        assert preference.teams == []
        assert preference.leagues == []
    
    def test_preference_one_to_one_user(self, test_db):
        """Test that one user can only have one preference (edge case)."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        pref1 = UserPreference(user_id=user.id, sports_domains=["Football"])
        pref2 = UserPreference(user_id=user.id, sports_domains=["NBA"])
        
        test_db.add(pref1)
        test_db.commit()
        
        test_db.add(pref2)
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_preference_requires_user(self, test_db):
        """Test that preference requires valid user (edge case)."""
        preference = UserPreference(
            user_id=99999,  # Non-existent user
            sports_domains=["Football"]
        )
        test_db.add(preference)
        
        with pytest.raises(IntegrityError):
            test_db.commit()


class TestNewsArticleModel:
    """Test suite for NewsArticle model."""
    
    def test_create_article(self, test_db):
        """Test creating a news article."""
        article = NewsArticle(
            title="Test Article",
            content="This is test content",
            source_url="https://example.com/article1",
            domain="Football",
            published_at=datetime.utcnow()
        )
        test_db.add(article)
        test_db.commit()
        
        assert article.id is not None
        assert article.title == "Test Article"
        assert article.domain == "Football"
        assert isinstance(article.created_at, datetime)
    
    def test_article_source_url_unique(self, test_db):
        """Test that source_url must be unique (edge case)."""
        article1 = NewsArticle(
            title="Article 1",
            content="Content 1",
            source_url="https://example.com/same",
            domain="Football"
        )
        test_db.add(article1)
        test_db.commit()
        
        article2 = NewsArticle(
            title="Article 2",
            content="Content 2",
            source_url="https://example.com/same",
            domain="NBA"
        )
        test_db.add(article2)
        
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_article_required_fields(self, test_db):
        """Test that required fields are enforced (edge case)."""
        # Missing title
        article = NewsArticle(
            content="Content",
            source_url="https://example.com",
            domain="Football"
        )
        test_db.add(article)
        with pytest.raises(IntegrityError):
            test_db.commit()
        
        test_db.rollback()
        
        # Missing content
        article = NewsArticle(
            title="Title",
            source_url="https://example.com",
            domain="Football"
        )
        test_db.add(article)
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_article_published_at_nullable(self, test_db):
        """Test that published_at can be null."""
        article = NewsArticle(
            title="Article",
            content="Content",
            source_url="https://example.com/article",
            domain="Football",
            published_at=None
        )
        test_db.add(article)
        test_db.commit()
        
        assert article.published_at is None


class TestNewsletterModel:
    """Test suite for Newsletter model."""
    
    def test_create_newsletter(self, test_db):
        """Test creating a newsletter."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        newsletter = Newsletter(
            user_id=user.id,
            content="Newsletter content here",
            period_type="daily",
            is_sent=False
        )
        test_db.add(newsletter)
        test_db.commit()
        
        assert newsletter.id is not None
        assert newsletter.period_type == "daily"
        assert newsletter.is_sent is False
        assert isinstance(newsletter.generated_at, datetime)
        assert newsletter.sent_at is None
    
    def test_newsletter_defaults(self, test_db):
        """Test default values for newsletter."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        test_db.add(user)
        test_db.commit()
        
        newsletter = Newsletter(
            user_id=user.id,
            content="Content",
            period_type="weekly"
        )
        test_db.add(newsletter)
        test_db.commit()
        
        assert newsletter.is_sent is False
        assert newsletter.sent_at is None
        assert isinstance(newsletter.generated_at, datetime)
    
    def test_newsletter_requires_user(self, test_db):
        """Test that newsletter requires valid user (edge case)."""
        newsletter = Newsletter(
            user_id=99999,  # Non-existent user
            content="Content",
            period_type="daily"
        )
        test_db.add(newsletter)
        
        with pytest.raises(IntegrityError):
            test_db.commit()
    
    def test_newsletter_cascade_delete(self, test_db):
        """Test cascade delete of newsletters when user is deleted."""
        user = User(
            email="test@example.com",
            password_hash="hash"
        )
        newsletter = Newsletter(
            user=user,
            content="Content",
            period_type="daily"
        )
        test_db.add(user)
        test_db.add(newsletter)
        test_db.commit()
        
        newsletter_id = newsletter.id
        
        test_db.delete(user)
        test_db.commit()
        
        deleted_newsletter = test_db.query(Newsletter).filter_by(id=newsletter_id).first()
        assert deleted_newsletter is None

