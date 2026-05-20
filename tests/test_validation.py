"""Tests for validation functionality."""
import pytest
from httpx import AsyncClient
from faker import Faker

fake = Faker()


class TestValidation:
    """Test suite for input validation."""
    
    @pytest.mark.asyncio
    async def test_create_user_invalid_age(self, async_client: AsyncClient):
        """Test user creation with invalid age.
        
        Args:
            async_client: Async HTTP client.
        """
        user_data = {
            "username": "testuser",
            "age": 17,  # Invalid: must be > 18
            "email": "test@example.com",
            "password": "Test@1234",
        }
        
        response = await async_client.post("/api/v1/users/register", json=user_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
        assert any("age" in str(error.get("loc", "")) for error in data["detail"])
    
    @pytest.mark.asyncio
    async def test_create_user_invalid_email(self, async_client: AsyncClient):
        """Test user creation with invalid email.
        
        Args:
            async_client: Async HTTP client.
        """
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "invalid-email",
            "password": "Test@1234",
        }
        
        response = await async_client.post("/api/v1/users/register", json=user_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    @pytest.mark.asyncio
    async def test_create_user_weak_password(self, async_client: AsyncClient):
        """Test user creation with weak password.
        
        Args:
            async_client: Async HTTP client.
        """
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "weak",  # Too short and missing requirements
        }
        
        response = await async_client.post("/api/v1/users/register", json=user_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    @pytest.mark.asyncio
    async def test_create_product_invalid_price(self, async_client: AsyncClient):
        """Test product creation with negative price.
        
        Args:
            async_client: Async HTTP client.
        """
        product_data = {
            "title": "Test Product",
            "price": -100,  # Invalid: must be > 0
            "count": 10,
            "description": "Test description",
        }
        
        response = await async_client.post("/api/v1/products/", json=product_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    @pytest.mark.asyncio
    async def test_create_product_invalid_count(self, async_client: AsyncClient):
        """Test product creation with negative count.
        
        Args:
            async_client: Async HTTP client.
        """
        product_data = {
            "title": "Test Product",
            "price": 99.99,
            "count": -5,  # Invalid: must be >= 0
            "description": "Test description",
        }
        
        response = await async_client.post("/api/v1/products/", json=product_data)
        
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
    
    @pytest.mark.asyncio
    async def test_custom_exception_a(self, async_client: AsyncClient):
        """Test CustomExceptionA endpoint.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.get("/api/v1/users/exception/a")
        
        assert response.status_code == 418
        data = response.json()
        assert data["error_type"] == "im_a_teapot"
        assert "I'm a teapot" in data["detail"]
    
    @pytest.mark.asyncio
    async def test_custom_exception_b(self, async_client: AsyncClient):
        """Test CustomExceptionB endpoint.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.get("/api/v1/users/exception/b")
        
        assert response.status_code == 451
        data = response.json()
        assert data["error_type"] == "unavailable_for_legal_reasons"
        assert "legal reasons" in data["detail"].lower()