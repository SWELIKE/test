"""
Media Article Schemas
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


class MediaArticleBase(BaseModel):
    title: str
    content: Optional[str] = None
    media_urls: Optional[List[str]] = None
    media_type: Optional[str] = None
    is_published: bool = False


class MediaArticleCreate(MediaArticleBase):
    pass


class MediaArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    media_urls: Optional[List[str]] = None
    media_type: Optional[str] = None
    is_published: Optional[bool] = None


class MediaArticleResponse(MediaArticleBase):
    id: int
    author_id: int
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

