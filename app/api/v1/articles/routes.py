"""
Article Routes
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.api.v1.articles import schemas
from app.api.v1.articles.service import ArticleService

router = APIRouter()


@router.get("/", response_model=List[schemas.ArticleResponse])
async def get_articles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    published_only: bool = Query(True),
    db: Session = Depends(get_db)
):
    """Get all articles"""
    service = ArticleService(db)
    return service.get_articles(skip=skip, limit=limit, published_only=published_only)


@router.get("/{article_id}", response_model=schemas.ArticleResponse)
async def get_article(
    article_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific article by ID"""
    service = ArticleService(db)
    article = service.get_article_by_id(article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article


@router.post("/", response_model=schemas.ArticleResponse, status_code=status.HTTP_201_CREATED)
async def create_article(
    article: schemas.ArticleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new article"""
    service = ArticleService(db)
    return service.create_article(article, current_user.id)


@router.put("/{article_id}", response_model=schemas.ArticleResponse)
async def update_article(
    article_id: int,
    article_update: schemas.ArticleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update an article"""
    service = ArticleService(db)
    article = service.update_article(article_id, article_update, current_user.id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article


@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_article(
    article_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete an article"""
    service = ArticleService(db)
    success = service.delete_article(article_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Article not found")


@router.get("/user/me", response_model=List[schemas.ArticleResponse])
async def get_my_articles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get current user's articles"""
    service = ArticleService(db)
    return service.get_user_articles(current_user.id, skip=skip, limit=limit)

