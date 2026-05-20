"""Test configuration and fixtures."""
import asyncio
from typing import AsyncGenerator, Generator
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool
from faker import Faker
from app.main import app
from app.database import Base, get_db
from app.config import settings

# Initialize Faker
fake = Faker()

# Test database URL
TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"

# Create test engine
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    echo=False,
    poolclass=NullPool,
)

# Create test session factory
TestSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


@pytest.fixture(scope="session")
def event_loop_policy():
    """Create event loop policy for async tests.
    
    Returns:
        Event loop policy instance.
    """
    return asyncio.get_event_loop_policy()


@pytest.fixture(autouse=True)
async def setup_database() -> AsyncGenerator:
    """Setup and teardown test database.
    
    Creates all tables before tests and drops them after.
    """
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    yield
    
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """Create test database session.
    
    Yields:
        AsyncSession: Test database session.
    """
    async with TestSessionLocal() as session:
        yield session


@pytest.fixture
async def async_client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Create async HTTP client for testing.
    
    Args:
        db_session: Database session fixture.
        
    Yields:
        AsyncClient: HTTP client for testing.
    """
    
    async def override_get_db():
        yield db_session
    
    app.dependency_overrides[get_db] = override_get_db
    
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
    
    app.dependency_overrides.clear()


@pytest.fixture
def fake_user_data() -> dict:
    """Generate fake user data for testing.
    
    Returns:
        dict: Fake user data.
    """
    return {
        "username": fake.user_name()[:20],
        "age": fake.random_int(min=19, max=100),
        "email": fake.email(),
        "password": "Test@1234",
        "phone": f"+1{fake.random_number(digits=10)}",
    }


@pytest.fixture
def fake_product_data() -> dict:
    """Generate fake product data for testing.
    
    Returns:
        dict: Fake product data.
    """
    return {
        "title": fake.catch_phrase()[:50],
        "price": round(fake.random_number(digits=5) / 100, 2),
        "count": fake.random_int(min=0, max=1000),
        "description": fake.text(max_nb_chars=200),
    }