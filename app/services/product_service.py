"""Product service with business logic."""
from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    """Service for product-related operations.
    
    Attributes:
        db: Async database session.
    """
    
    def __init__(self, db: AsyncSession) -> None:
        """Initialize service with database session.
        
        Args:
            db: Async database session.
        """
        self.db = db
    
    async def create_product(self, product_data: ProductCreate) -> Product:
        """Create a new product.
        
        Args:
            product_data: Product creation data.
            
        Returns:
            Product: Created product instance.
        """
        product = Product(**product_data.model_dump())
        self.db.add(product)
        await self.db.flush()
        await self.db.refresh(product)
        return product
    
    async def get_products(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """Get all products with pagination.
        
        Args:
            skip: Number of records to skip.
            limit: Maximum number of records to return.
            
        Returns:
            List[Product]: List of products.
        """
        query = select(Product).offset(skip).limit(limit).order_by(Product.id)
        result = await self.db.execute(query)
        return list(result.scalars().all())
    
    async def get_product(self, product_id: int) -> Optional[Product]:
        """Get a product by ID.
        
        Args:
            product_id: Product identifier.
            
        Returns:
            Optional[Product]: Product if found, None otherwise.
        """
        query = select(Product).where(Product.id == product_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
    
    async def update_product(
        self, product_id: int, product_data: ProductUpdate
    ) -> Optional[Product]:
        """Update an existing product.
        
        Args:
            product_id: Product identifier.
            product_data: Product update data.
            
        Returns:
            Optional[Product]: Updated product if found, None otherwise.
        """
        product = await self.get_product(product_id)
        if not product:
            return None
        
        update_data = product_data.model_dump(exclude_unset=True)
        if update_data:
            for field, value in update_data.items():
                setattr(product, field, value)
            await self.db.flush()
            await self.db.refresh(product)
        
        return product
    
    async def delete_product(self, product_id: int) -> bool:
        """Delete a product by ID.
        
        Args:
            product_id: Product identifier.
            
        Returns:
            bool: True if deleted, False if not found.
        """
        product = await self.get_product(product_id)
        if not product:
            return False
        
        await self.db.delete(product)
        await self.db.flush()
        return True