"""
Article Service
"""
from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.article import Article
from app.api.v1.articles import schemas


class ArticleService:
    def __init__(self, db: Session):
        self.db = db

    def get_articles(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        published_only: bool = True
    ) -> List[Article]:
        """Get all articles"""
        query = self.db.query(Article)
        if published_only:
            query = query.filter(Article.is_published == True)
        return query.order_by(Article.created_at.desc()).offset(skip).limit(limit).all()

    def get_article_by_id(self, article_id: int) -> Optional[Article]:
        """Get article by ID"""
        return self.db.query(Article).filter(Article.id == article_id).first()

    def create_article(self, article_data: schemas.ArticleCreate, author_id: int) -> Article:
        """Create a new article"""
        article_dict = article_data.model_dump()
        if article_dict.get("is_published"):
            article_dict["published_at"] = datetime.utcnow()
        
        article = Article(**article_dict, author_id=author_id)
        self.db.add(article)
        self.db.commit()
        self.db.refresh(article)
        return article

    def update_article(
        self, 
        article_id: int, 
        article_update: schemas.ArticleUpdate,
        user_id: int
    ) -> Optional[Article]:
        """Update an article"""
        article = self.db.query(Article).filter(Article.id == article_id).first()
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

    def delete_article(self, article_id: int, user_id: int) -> bool:
        """Delete an article"""
        article = self.db.query(Article).filter(Article.id == article_id).first()
        if not article or article.author_id != user_id:
            return False
        
        self.db.delete(article)
        self.db.commit()
        return True

    def get_user_articles(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Article]:
        """Get all articles by a user"""
        return (
            self.db.query(Article)
            .filter(Article.author_id == user_id)
            .order_by(Article.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

