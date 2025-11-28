"""
Media Article Routes
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.api.v1.media_articles import schemas
from app.api.v1.media_articles.service import MediaArticleService

router = APIRouter()


@router.get("/", response_model=List[schemas.MediaArticleResponse])
async def get_media_articles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    published_only: bool = Query(True),
    db: Session = Depends(get_db)
):
    """Get all media articles"""
    service = MediaArticleService(db)
    return service.get_media_articles(skip=skip, limit=limit, published_only=published_only)


@router.get("/{article_id}", response_model=schemas.MediaArticleResponse)
async def get_media_article(
    article_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific media article by ID"""
    service = MediaArticleService(db)
    article = service.get_media_article_by_id(article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Media article not found")
    return article


@router.post("/", response_model=schemas.MediaArticleResponse, status_code=status.HTTP_201_CREATED)
async def create_media_article(
    article: schemas.MediaArticleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new media article"""
    service = MediaArticleService(db)
    return service.create_media_article(article, current_user.id)


@router.put("/{article_id}", response_model=schemas.MediaArticleResponse)
async def update_media_article(
    article_id: int,
    article_update: schemas.MediaArticleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a media article"""
    service = MediaArticleService(db)
    article = service.update_media_article(article_id, article_update, current_user.id)
    if not article:
        raise HTTPException(status_code=404, detail="Media article not found")
    return article


@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_media_article(
    article_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a media article"""
    service = MediaArticleService(db)
    success = service.delete_media_article(article_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Media article not found")


@router.get("/user/me", response_model=List[schemas.MediaArticleResponse])
async def get_my_media_articles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get current user's media articles"""
    service = MediaArticleService(db)
    return service.get_user_media_articles(current_user.id, skip=skip, limit=limit)

