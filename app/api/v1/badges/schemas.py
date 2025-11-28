"""
Badge Schemas
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BadgeBase(BaseModel):
    name: str
    description: Optional[str] = None
    icon_url: Optional[str] = None


class BadgeCreate(BadgeBase):
    pass


class BadgeResponse(BadgeBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserBadgeResponse(BaseModel):
    id: int
    user_id: int
    badge_id: int
    earned_at: datetime
    badge: BadgeResponse

    model_config = ConfigDict(from_attributes=True)

