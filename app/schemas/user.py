"""User schemas for request/response validation."""
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict


class UserCreate(BaseModel):
    """Schema for user registration."""
    
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
        description="Username (alphanumeric and underscore only)",
        examples=["john_doe"],
    )
    age: int = Field(
        ...,
        gt=18,
        description="User age (must be greater than 18)",
        examples=[25],
    )
    email: EmailStr = Field(
        ...,
        description="Valid email address",
        examples=["john@example.com"],
    )
    password: str = Field(
        ...,
        min_length=8,
        max_length=16,
        description="Password (8-16 characters)",
        examples=["SecureP@ss1"],
    )
    phone: Optional[str] = Field(
        None,
        pattern=r"^\+?[1-9]\d{1,14}$",
        description="Optional phone number in E.164 format",
        examples=["+1234567890"],
    )
    
    @field_validator('password')
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        """Validate password meets security requirements.
        
        Args:
            v: Password value to validate.
            
        Returns:
            str: Validated password.
            
        Raises:
            ValueError: If password doesn't meet requirements.
        """
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.islower() for c in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        if not any(c in "!@#$%^&*(),.?\":{}|<>" for c in v):
            raise ValueError("Password must contain at least one special character")
        return v


class UserResponse(BaseModel):
    """Schema for user response."""
    
    id: int
    username: str
    age: int
    email: str
    phone: Optional[str] = None
    
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "username": "john_doe",
                "age": 25,
                "email": "john@example.com",
                "phone": "+1234567890",
            }
        },
    )