"""
Media Article Service
"""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.media_article import MediaArticle
from app.api.v1.media_articles import schemas


class MediaArticleService:
    def __init__(self, db: Session):
        self.db = db

    def get_media_articles(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        published_only: bool = True
    ) -> List[MediaArticle]:
        """Get all media articles"""
        query = self.db.query(MediaArticle)
        if published_only:
            query = query.filter(MediaArticle.is_published == True)
        return query.order_by(MediaArticle.created_at.desc()).offset(skip).limit(limit).all()

    def get_media_article_by_id(self, article_id: int) -> Optional[MediaArticle]:
        """Get media article by ID"""
        return self.db.query(MediaArticle).filter(MediaArticle.id == article_id).first()

    def create_media_article(
        self, 
        article_data: schemas.MediaArticleCreate, 
        author_id: int
    ) -> MediaArticle:
        """Create a new media article"""
        article_dict = article_data.model_dump()
        if article_dict.get("is_published"):
            article_dict["published_at"] = datetime.utcnow()
        
        article = MediaArticle(**article_dict, author_id=author_id)
        self.db.add(article)
        self.db.commit()
        self.db.refresh(article)
        return article

    def update_media_article(
        self, 
        article_id: int, 
        article_update: schemas.MediaArticleUpdate,
        user_id: int
    ) -> Optional[MediaArticle]:
        """Update a media article"""
        article = self.db.query(MediaArticle).filter(MediaArticle.id == article_id).first()
        if not article:
            return None
        
        # Check if user is the author
        if article.author_id != user_id:
            return None
        
        update_data = article_update.model_dump(exclude_unset=True)
        
        # Handle published_at timestamp
        if "is_published" in update_data:
            if update_data["is_published"] and not article.is_published:
                update_data["published_at"] = datetime.utcnow()
            elif not update_data["is_published"]:
                update_data["published_at"] = None
        
        for field, value in update_data.items():
            setattr(article, field, value)
        
        self.db.commit()
        self.db.refresh(article)
        return article

    def delete_media_article(self, article_id: int, user_id: int) -> bool:
        """Delete a media article"""
        article = self.db.query(MediaArticle).filter(MediaArticle.id == article_id).first()
        if not article or article.author_id != user_id:
            return False
        
        self.db.delete(article)
        self.db.commit()
        return True

    def get_user_media_articles(
        self, 
        user_id: int, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[MediaArticle]:
        """Get all media articles by a user"""
        return (
            self.db.query(MediaArticle)
            .filter(MediaArticle.author_id == user_id)
            .order_by(MediaArticle.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

