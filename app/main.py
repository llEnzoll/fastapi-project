"""Main FastAPI application module."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db, close_db
from app.routes import products_router, users_router
from app.exceptions.handlers import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler.
    
    Handles startup and shutdown events.
    
    Args:
        app: FastAPI application instance.
    """
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()


def create_application() -> FastAPI:
    """Create and configure FastAPI application.
    
    Returns:
        FastAPI: Configured application instance.
    """
    app = FastAPI(
        title="FastAPI Backend Project",
        description="Production-ready FastAPI backend with PostgreSQL, Alembic, and Docker",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Register exception handlers
    register_exception_handlers(app)
    
    # Include routers
    app.include_router(products_router)
    app.include_router(users_router)
    
    return app


app = create_application()


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint returning API information.
    
    Returns:
        dict: API information.
    """
    return {
        "message": "Welcome to FastAPI Backend Project",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint.
    
    Returns:
        dict: Health status.
    """
    return {
        "status": "healthy",
        "service": "FastAPI Backend Project",
    }