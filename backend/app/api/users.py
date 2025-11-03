"""
User preferences API endpoints.

This module defines FastAPI routes for managing user preferences
including getting and updating personalized sports preferences.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, UserPreference
from app.schemas import UserPreferenceUpdate, UserPreferenceResponse
from app.api.dependencies import get_current_active_user

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/preferences", response_model=UserPreferenceResponse)
def get_user_preferences(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> UserPreferenceResponse:
    """
    Get current user's preferences.
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        UserPreferenceResponse: User preferences data
        
    Raises:
        HTTPException: If preferences not found
    """
    preferences = db.query(UserPreference).filter(
        UserPreference.user_id == current_user.id
    ).first()
    
    if not preferences:
        # Return default preferences if not found
        preferences = UserPreference(
            user_id=current_user.id,
            sports_domains=[],
            teams=[],
            leagues=[]
        )
        db.add(preferences)
        db.commit()
        db.refresh(preferences)
    
    return UserPreferenceResponse.model_validate(preferences)


@router.put("/preferences", response_model=UserPreferenceResponse)
def update_user_preferences(
    preference_data: UserPreferenceUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> UserPreferenceResponse:
    """
    Update or create user preferences.
    
    Args:
        preference_data: Updated preference data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        UserPreferenceResponse: Updated preferences
    """
    preferences = db.query(UserPreference).filter(
        UserPreference.user_id == current_user.id
    ).first()
    
    if preferences:
        # Update existing preferences
        preferences.sports_domains = preference_data.sports_domains
        preferences.teams = preference_data.teams
        preferences.leagues = preference_data.leagues
    else:
        # Create new preferences
        preferences = UserPreference(
            user_id=current_user.id,
            sports_domains=preference_data.sports_domains,
            teams=preference_data.teams,
            leagues=preference_data.leagues
        )
        db.add(preferences)
    
    db.commit()
    db.refresh(preferences)
    
    return UserPreferenceResponse.model_validate(preferences)

