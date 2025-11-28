"""
Badge Routes
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.api.v1.badges import schemas
from app.api.v1.badges.service import BadgeService

router = APIRouter()


@router.get("/", response_model=List[schemas.BadgeResponse])
async def get_all_badges(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all available badges"""
    service = BadgeService(db)
    return service.get_all_badges(skip=skip, limit=limit)


@router.get("/{badge_id}", response_model=schemas.BadgeResponse)
async def get_badge(
    badge_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific badge by ID"""
    service = BadgeService(db)
    badge = service.get_badge_by_id(badge_id)
    if not badge:
        raise HTTPException(status_code=404, detail="Badge not found")
    return badge


@router.post("/", response_model=schemas.BadgeResponse, status_code=status.HTTP_201_CREATED)
async def create_badge(
    badge: schemas.BadgeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new badge (admin only)"""
    if not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    service = BadgeService(db)
    return service.create_badge(badge)


@router.get("/user/me", response_model=List[schemas.UserBadgeResponse])
async def get_my_badges(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get current user's badges"""
    service = BadgeService(db)
    return service.get_user_badges(current_user.id)


@router.post("/{badge_id}/award/{user_id}", response_model=schemas.UserBadgeResponse)
async def award_badge_to_user(
    badge_id: int,
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Award a badge to a user (admin only)"""
    if not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    service = BadgeService(db)
    return service.award_badge_to_user(user_id, badge_id)

