"""Tests for user endpoints."""
import pytest
from httpx import AsyncClient


class TestUserEndpoints:
    """Test suite for user-related endpoints."""
    
    @pytest.mark.asyncio
    async def test_create_user_success(
        self, async_client: AsyncClient, fake_user_data: dict
    ):
        """Test successful user creation.
        
        Args:
            async_client: Async HTTP client.
            fake_user_data: Generated fake user data.
        """
        response = await async_client.post(
            "/api/v1/users/register", json=fake_user_data
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == fake_user_data["username"]
        assert data["email"] == fake_user_data["email"]
        assert data["age"] == fake_user_data["age"]
        assert "password" not in data
        assert "id" in data
    
    @pytest.mark.asyncio
    async def test_get_user_success(
        self, async_client: AsyncClient, fake_user_data: dict
    ):
        """Test getting an existing user.
        
        Args:
            async_client: Async HTTP client.
            fake_user_data: Generated fake user data.
        """
        # First create a user
        create_response = await async_client.post(
            "/api/v1/users/register", json=fake_user_data
        )
        assert create_response.status_code == 201
        user_id = create_response.json()["id"]
        
        # Then get the user
        response = await async_client.get(f"/api/v1/users/{user_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["username"] == fake_user_data["username"]
    
    @pytest.mark.asyncio
    async def test_get_user_not_found(self, async_client: AsyncClient):
        """Test getting a non-existent user.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.get("/api/v1/users/99999")
        
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_delete_user_success(
        self, async_client: AsyncClient, fake_user_data: dict
    ):
        """Test deleting an existing user.
        
        Args:
            async_client: Async HTTP client.
            fake_user_data: Generated fake user data.
        """
        # Create a user first
        create_response = await async_client.post(
            "/api/v1/users/register", json=fake_user_data
        )
        assert create_response.status_code == 201
        user_id = create_response.json()["id"]
        
        # Delete the user
        response = await async_client.delete(f"/api/v1/users/{user_id}")
        
        assert response.status_code == 204
        
        # Verify user is deleted
        get_response = await async_client.get(f"/api/v1/users/{user_id}")
        assert get_response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_delete_user_not_found(self, async_client: AsyncClient):
        """Test deleting a non-existent user.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.delete("/api/v1/users/99999")
        
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_create_duplicate_username(
        self, async_client: AsyncClient, fake_user_data: dict
    ):
        """Test creating a user with duplicate username.
        
        Args:
            async_client: Async HTTP client.
            fake_user_data: Generated fake user data.
        """
        # Create first user
        await async_client.post("/api/v1/users/register", json=fake_user_data)
        
        # Try to create user with same username but different email
        duplicate_data = fake_user_data.copy()
        duplicate_data["email"] = "different@email.com"
        
        response = await async_client.post(
            "/api/v1/users/register", json=duplicate_data
        )
        
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_create_duplicate_email(
        self, async_client: AsyncClient, fake_user_data: dict
    ):
        """Test creating a user with duplicate email.
        
        Args:
            async_client: Async HTTP client.
            fake_user_data: Generated fake user data.
        """
        # Create first user
        await async_client.post("/api/v1/users/register", json=fake_user_data)
        
        # Try to create user with same email but different username
        duplicate_data = fake_user_data.copy()
        duplicate_data["username"] = "different_user"
        
        response = await async_client.post(
            "/api/v1/users/register", json=duplicate_data
        )
        
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()