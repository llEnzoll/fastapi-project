"""API routes package."""
from app.routes.products import router as products_router
from app.routes.users import router as users_router

__all__ = ["products_router", "users_router"]