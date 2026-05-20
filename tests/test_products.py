"""Tests for product endpoints."""
import pytest
from httpx import AsyncClient


class TestProductEndpoints:
    """Test suite for product-related endpoints."""
    
    @pytest.mark.asyncio
    async def test_create_product_success(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test successful product creation.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        response = await async_client.post(
            "/api/v1/products/", json=fake_product_data
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == fake_product_data["title"]
        assert data["price"] == fake_product_data["price"]
        assert data["count"] == fake_product_data["count"]
        assert data["description"] == fake_product_data["description"]
        assert "id" in data
    
    @pytest.mark.asyncio
    async def test_get_all_products(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test getting all products.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        # Create a few products first
        for _ in range(3):
            await async_client.post("/api/v1/products/", json=fake_product_data)
        
        response = await async_client.get("/api/v1/products/")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 3
    
    @pytest.mark.asyncio
    async def test_get_product_success(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test getting a specific product.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        # Create a product
        create_response = await async_client.post(
            "/api/v1/products/", json=fake_product_data
        )
        assert create_response.status_code == 201
        product_id = create_response.json()["id"]
        
        # Get the product
        response = await async_client.get(f"/api/v1/products/{product_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == product_id
        assert data["title"] == fake_product_data["title"]
    
    @pytest.mark.asyncio
    async def test_get_product_not_found(self, async_client: AsyncClient):
        """Test getting a non-existent product.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.get("/api/v1/products/99999")
        
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_update_product_success(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test updating an existing product.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        # Create a product
        create_response = await async_client.post(
            "/api/v1/products/", json=fake_product_data
        )
        assert create_response.status_code == 201
        product_id = create_response.json()["id"]
        
        # Update the product
        update_data = {
            "title": "Updated Product Title",
            "price": 199.99,
        }
        
        response = await async_client.put(
            f"/api/v1/products/{product_id}", json=update_data
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["price"] == update_data["price"]
        # Count should remain unchanged
        assert data["count"] == fake_product_data["count"]
    
    @pytest.mark.asyncio
    async def test_update_product_not_found(self, async_client: AsyncClient):
        """Test updating a non-existent product.
        
        Args:
            async_client: Async HTTP client.
        """
        update_data = {"title": "Updated Title"}
        
        response = await async_client.put(
            "/api/v1/products/99999", json=update_data
        )
        
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_delete_product_success(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test deleting an existing product.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        # Create a product
        create_response = await async_client.post(
            "/api/v1/products/", json=fake_product_data
        )
        assert create_response.status_code == 201
        product_id = create_response.json()["id"]
        
        # Delete the product
        response = await async_client.delete(f"/api/v1/products/{product_id}")
        
        assert response.status_code == 204
        
        # Verify product is deleted
        get_response = await async_client.get(f"/api/v1/products/{product_id}")
        assert get_response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_delete_product_not_found(self, async_client: AsyncClient):
        """Test deleting a non-existent product.
        
        Args:
            async_client: Async HTTP client.
        """
        response = await async_client.delete("/api/v1/products/99999")
        
        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_product_pagination(
        self, async_client: AsyncClient, fake_product_data: dict
    ):
        """Test product pagination.
        
        Args:
            async_client: Async HTTP client.
            fake_product_data: Generated fake product data.
        """
        # Create 10 products
        for _ in range(10):
            product_data = fake_product_data.copy()
            product_data["title"] = f"Product {_}"
            await async_client.post("/api/v1/products/", json=product_data)
        
        # Test with limit
        response = await async_client.get("/api/v1/products/?skip=0&limit=5")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 5
        
        # Test with offset
        response = await async_client.get("/api/v1/products/?skip=5&limit=5")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 5