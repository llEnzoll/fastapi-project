"""Product routes for CRUD operations."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services.product_service import ProductService

router = APIRouter(
    prefix="/api/v1/products",
    tags=["Products"],
    responses={
        404: {"description": "Product not found"},
        500: {"description": "Internal server error"},
    },
)


@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    description="Create a new product with the provided data",
)
async def create_product(
    product_data: ProductCreate,
    db: AsyncSession = Depends(get_db),
) -> ProductResponse:
    """Create a new product.
    
    Args:
        product_data: Product creation data.
        db: Database session.
        
    Returns:
        ProductResponse: Created product.
    """
    product_service = ProductService(db)
    product = await product_service.create_product(product_data)
    return ProductResponse.model_validate(product)


@router.get(
    "/",
    response_model=List[ProductResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all products",
    description="Retrieve all products with optional pagination",
)
async def get_products(
    skip: int = Query(0, ge=0, description="Number of products to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of products to return"),
    db: AsyncSession = Depends(get_db),
) -> List[ProductResponse]:
    """Get all products with pagination.
    
    Args:
        skip: Number of records to skip.
        limit: Maximum number of records to return.
        db: Database session.
        
    Returns:
        List[ProductResponse]: List of products.
    """
    product_service = ProductService(db)
    products = await product_service.get_products(skip=skip, limit=limit)
    return [ProductResponse.model_validate(p) for p in products]


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
    summary="Get a product by ID",
    description="Retrieve a specific product by its ID",
)
async def get_product(
    product_id: int,
    db: AsyncSession = Depends(get_db),
) -> ProductResponse:
    """Get a product by ID.
    
    Args:
        product_id: Product identifier.
        db: Database session.
        
    Returns:
        ProductResponse: Product data.
        
    Raises:
        HTTPException: If product not found.
    """
    product_service = ProductService(db)
    product = await product_service.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )
    return ProductResponse.model_validate(product)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK,
    summary="Update a product",
    description="Update an existing product by its ID",
)
async def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: AsyncSession = Depends(get_db),
) -> ProductResponse:
    """Update a product.
    
    Args:
        product_id: Product identifier.
        product_data: Product update data.
        db: Database session.
        
    Returns:
        ProductResponse: Updated product.
        
    Raises:
        HTTPException: If product not found.
    """
    product_service = ProductService(db)
    product = await product_service.update_product(product_id, product_data)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )
    return ProductResponse.model_validate(product)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a product",
    description="Delete a product by its ID",
)
async def delete_product(
    product_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a product.
    
    Args:
        product_id: Product identifier.
        db: Database session.
        
    Raises:
        HTTPException: If product not found.
    """
    product_service = ProductService(db)
    deleted = await product_service.delete_product(product_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )