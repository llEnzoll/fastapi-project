"""Product database model."""
from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Product(Base):
    """Product model representing items in the store.
    
    Attributes:
        id: Unique identifier for the product.
        title: Product title/name.
        price: Product price.
        count: Available quantity.
        description: Product description.
    """
    
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True,
    )
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )
    price: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )
    count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )
    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        default="",
    )
    
    def __repr__(self) -> str:
        """String representation of the Product."""
        return f"<Product(id={self.id}, title='{self.title}', price={self.price})>"
    
    def to_dict(self) -> dict:
        """Convert product to dictionary.
        
        Returns:
            dict: Product data as dictionary.
        """
        return {
            "id": self.id,
            "title": self.title,
            "price": self.price,
            "count": self.count,
            "description": self.description,
        }