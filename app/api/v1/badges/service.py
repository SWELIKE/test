"""
Badge Service
"""
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import and_

from app.models.badge import Badge, UserBadge
from app.api.v1.badges import schemas


class BadgeService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_badges(self, skip: int = 0, limit: int = 100) -> List[Badge]:
        """Get all badges"""
        return self.db.query(Badge).offset(skip).limit(limit).all()

    def get_badge_by_id(self, badge_id: int) -> Optional[Badge]:
        """Get badge by ID"""
        return self.db.query(Badge).filter(Badge.id == badge_id).first()

    def create_badge(self, badge_data: schemas.BadgeCreate) -> Badge:
        """Create a new badge"""
        badge = Badge(**badge_data.model_dump())
        self.db.add(badge)
        self.db.commit()
        self.db.refresh(badge)
        return badge

    def get_user_badges(self, user_id: int) -> List[UserBadge]:
        """Get all badges for a user"""
        return (
            self.db.query(UserBadge)
            .options(joinedload(UserBadge.badge))
            .filter(UserBadge.user_id == user_id)
            .all()
        )

    def award_badge_to_user(self, user_id: int, badge_id: int) -> UserBadge:
        """Award a badge to a user"""
        # Check if user already has this badge
        existing = (
            self.db.query(UserBadge)
            .options(joinedload(UserBadge.badge))
            .filter(and_(UserBadge.user_id == user_id, UserBadge.badge_id == badge_id))
            .first()
        )
        if existing:
            return existing

        user_badge = UserBadge(user_id=user_id, badge_id=badge_id)
        self.db.add(user_badge)
        self.db.commit()
        self.db.refresh(user_badge)
        # Reload with badge relationship
        return (
            self.db.query(UserBadge)
            .options(joinedload(UserBadge.badge))
            .filter(UserBadge.id == user_badge.id)
            .first()
        )

