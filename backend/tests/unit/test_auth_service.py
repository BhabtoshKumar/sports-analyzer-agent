"""
Unit tests for authentication service.

Following TDD: Tests are written first before implementation.
Tests cover password hashing, JWT token generation, and edge cases.
"""

import pytest
from datetime import timedelta
from jose import jwt

from app.utils.security import verify_password, get_password_hash
from app.utils.jwt_utils import create_access_token, verify_token
from app.config import settings


class TestPasswordHashing:
    """Test suite for password hashing functions."""
    
    def test_hash_password(self):
        """Test that password is hashed correctly."""
        password = "TestPassword123!"
        hashed = get_password_hash(password)
        
        assert hashed != password  # Should be different from original
        assert len(hashed) > 0
        assert hashed.startswith("$2b$")  # bcrypt hash format
    
    def test_verify_correct_password(self):
        """Test verifying correct password."""
        password = "TestPassword123!"
        hashed = get_password_hash(password)
        
        assert verify_password(password, hashed) is True
    
    def test_verify_incorrect_password(self):
        """Test verifying incorrect password (edge case)."""
        password = "TestPassword123!"
        wrong_password = "WrongPassword123!"
        hashed = get_password_hash(password)
        
        assert verify_password(wrong_password, hashed) is False
    
    def test_verify_empty_password(self):
        """Test edge case: empty password."""
        password = ""
        hashed = get_password_hash(password)
        
        assert verify_password(password, hashed) is True
    
    def test_verify_special_characters_password(self):
        """Test password with special characters."""
        password = "P@ssw0rd!@#$%^&*()"
        hashed = get_password_hash(password)
        
        assert verify_password(password, hashed) is True
    
    def test_different_passwords_different_hashes(self):
        """Test that same password produces different hash (salt)."""
        password = "TestPassword123!"
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)
        
        # Due to salt, hashes should be different
        assert hash1 != hash2
        # But both should verify correctly
        assert verify_password(password, hash1) is True
        assert verify_password(password, hash2) is True


class TestJWTTokenGeneration:
    """Test suite for JWT token functions."""
    
    def test_create_access_token(self):
        """Test creating access token."""
        data = {"sub": "test@example.com"}
        token = create_access_token(data)
        
        assert token is not None
        assert isinstance(token, str)
        assert len(token) > 0
    
    def test_token_contains_correct_data(self):
        """Test that token contains correct user data."""
        email = "test@example.com"
        data = {"sub": email}
        token = create_access_token(data)
        
        decoded = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        
        assert decoded["sub"] == email
        assert "exp" in decoded  # Expiration should be present
    
    def test_token_expiration(self):
        """Test that token has correct expiration time."""
        email = "test@example.com"
        data = {"sub": email}
        expires_delta = timedelta(minutes=15)
        token = create_access_token(data, expires_delta=expires_delta)
        
        decoded = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        
        # Check expiration is approximately correct (within 1 second tolerance)
        from datetime import datetime, timezone
        exp_time = datetime.fromtimestamp(decoded["exp"], tz=timezone.utc)
        now = datetime.now(timezone.utc)
        expected_exp = now + expires_delta
        
        # Allow 5 second tolerance for execution time
        assert abs((exp_time - expected_exp).total_seconds()) < 5
    
    def test_verify_valid_token(self):
        """Test verifying a valid token."""
        email = "test@example.com"
        data = {"sub": email}
        token = create_access_token(data)
        
        payload = verify_token(token)
        
        assert payload is not None
        assert payload["sub"] == email
    
    def test_verify_invalid_token(self):
        """Test verifying invalid token (edge case)."""
        invalid_token = "invalid.token.here"
        
        with pytest.raises(Exception):  # Should raise JWTError
            verify_token(invalid_token)
    
    def test_verify_expired_token(self):
        """Test verifying expired token (edge case)."""
        email = "test@example.com"
        data = {"sub": email}
        # Create token with negative expiration (already expired)
        expired_token = create_access_token(data, expires_delta=timedelta(seconds=-1))
        
        # Wait a moment to ensure expiration
        import time
        time.sleep(1)
        
        with pytest.raises(Exception):  # Should raise ExpiredSignatureError
            verify_token(expired_token)
    
    def test_verify_token_wrong_secret(self):
        """Test verifying token with wrong secret key (edge case)."""
        email = "test@example.com"
        data = {"sub": email}
        token = create_access_token(data)
        
        # Try to decode with wrong secret
        wrong_secret = "wrong_secret_key"
        with pytest.raises(Exception):  # Should raise JWTError
            jwt.decode(
                token,
                wrong_secret,
                algorithms=[settings.algorithm]
            )
    
    def test_token_with_additional_claims(self):
        """Test token creation with additional claims."""
        email = "test@example.com"
        data = {
            "sub": email,
            "user_id": 123,
            "is_admin": True
        }
        token = create_access_token(data)
        
        decoded = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        
        assert decoded["sub"] == email
        assert decoded["user_id"] == 123
        assert decoded["is_admin"] is True

