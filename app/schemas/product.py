"""Product schemas for request/response validation."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class ProductBase(BaseModel):
    """Base product schema with common attributes."""
    title: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Product title",
        examples=["MacBook Pro 16"],
    )
    price: float = Field(
        ...,
        gt=0,
        description="Product price",
        examples=[2499.99],
    )
    count: int = Field(
        ...,
        ge=0,
        description="Available quantity",
        examples=[10],
    )


class ProductCreate(ProductBase):
    """Schema for creating a new product."""
    description: str = Field(
        default="",
        min_length=1,
        max_length=5000,
        description="Product description",
        examples=["Apple MacBook Pro 16-inch with M3 Pro chip"],
    )


class ProductUpdate(BaseModel):
    """Schema for updating an existing product."""
    title: Optional[str] = Field(
        None,
        min_length=1,
        max_length=255,
        description="Product title",
    )
    price: Optional[float] = Field(
        None,
        gt=0,
        description="Product price",
    )
    count: Optional[int] = Field(
        None,
        ge=0,
        description="Available quantity",
    )
    description: Optional[str] = Field(
        None,
        min_length=1,
        max_length=5000,
        description="Product description",
    )


class ProductResponse(ProductBase):
    """Schema for product response."""
    id: int
    description: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "MacBook Pro 16",
                "price": 2499.99,
                "count": 10,
                "description": "Apple MacBook Pro 16-inch with M3 Pro chip",
            }
        },
    )