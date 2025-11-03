"""
Integration tests for user preferences API endpoints.

Following TDD: Tests are written first before implementation.
Tests cover preference CRUD operations and edge cases.
"""

import pytest
from fastapi import status


class TestUserPreferencesEndpoint:
    """Test suite for user preferences endpoints."""
    
    def test_get_preferences_success(self, client, test_db, sample_user_data, sample_preferences):
        """Test getting user preferences with valid auth."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        # Set preferences first
        client.put(
            "/api/users/preferences",
            json=sample_preferences,
            headers={"Authorization": f"Bearer {token}"}
        )
        
        # Get preferences
        response = client.get(
            "/api/users/preferences",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["sports_domains"] == sample_preferences["sports_domains"]
        assert data["teams"] == sample_preferences["teams"]
    
    def test_update_preferences_success(self, client, test_db, sample_user_data, sample_preferences):
        """Test updating user preferences."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        # Update preferences
        response = client.put(
            "/api/users/preferences",
            json=sample_preferences,
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["sports_domains"] == sample_preferences["sports_domains"]
        assert data["teams"] == sample_preferences["teams"]
        assert data["leagues"] == sample_preferences["leagues"]
    
    def test_update_preferences_creates_if_not_exists(self, client, test_db, sample_user_data, sample_preferences):
        """Test that updating preferences creates them if they don't exist."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        # Update preferences (should create)
        response = client.put(
            "/api/users/preferences",
            json=sample_preferences,
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == status.HTTP_200_OK
    
    def test_update_preferences_unauthorized(self, client, sample_preferences):
        """Test updating preferences without authentication (edge case)."""
        response = client.put(
            "/api/users/preferences",
            json=sample_preferences
        )
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_update_preferences_empty_lists(self, client, test_db, sample_user_data):
        """Test updating preferences with empty lists (edge case)."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        empty_prefs = {
            "sports_domains": [],
            "teams": [],
            "leagues": []
        }
        
        response = client.put(
            "/api/users/preferences",
            json=empty_prefs,
            headers={"Authorization": f"Bearer {token}"}
        )
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["sports_domains"] == []
        assert data["teams"] == []
    
    def test_update_preferences_invalid_data(self, client, test_db, sample_user_data):
        """Test updating preferences with invalid data structure (edge case)."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        # Invalid: missing required fields
        response = client.put(
            "/api/users/preferences",
            json={"sports_domains": ["Football"]},  # Missing teams and leagues
            headers={"Authorization": f"Bearer {token}"}
        )
        
        # Should either accept with defaults or reject
        assert response.status_code in [
            status.HTTP_200_OK,
            status.HTTP_422_UNPROCESSABLE_ENTITY
        ]
    
    def test_get_preferences_not_found(self, client, test_db, sample_user_data):
        """Test getting preferences when they don't exist (edge case)."""
        # Create user and login
        client.post("/api/auth/signup", json=sample_user_data)
        login_response = client.post("/api/auth/login", json=sample_user_data)
        token = login_response.json()["access_token"]
        
        # Get preferences (should return defaults or 404)
        response = client.get(
            "/api/users/preferences",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        # Should either return defaults or 404
        assert response.status_code in [
            status.HTTP_200_OK,
            status.HTTP_404_NOT_FOUND
        ]

