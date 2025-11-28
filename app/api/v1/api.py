"""
API v1 Router - Aggregates all API routes
"""
from fastapi import APIRouter

from app.api.v1 import auth, stripe, badges, articles, media_articles

api_router = APIRouter()

# Include all feature routers
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(stripe.router, prefix="/stripe", tags=["stripe"])
api_router.include_router(badges.router, prefix="/badges", tags=["badges"])
api_router.include_router(articles.router, prefix="/articles", tags=["articles"])
api_router.include_router(media_articles.router, prefix="/media-articles", tags=["media-articles"])

