"""Error response schemas."""
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    """Detailed error information."""
    loc: Optional[List[str]] = Field(None, description="Error location")
    msg: str = Field(..., description="Error message")
    type: str = Field(..., description="Error type")


class ErrorResponse(BaseModel):
    """Standard error response schema."""
    detail: str = Field(..., description="Error detail message")
    status_code: int = Field(..., description="HTTP status code")
    error_type: str = Field(..., description="Error type")
    timestamp: Optional[str] = Field(None, description="Error timestamp")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "detail": "Resource not found",
                "status_code": 404,
                "error_type": "not_found",
                "timestamp": "2024-01-01T00:00:00Z",
            }
        }
    }


class ValidationErrorResponse(BaseModel):
    """Validation error response schema."""
    detail: List[ErrorDetail] = Field(..., description="List of validation errors")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "detail": [
                    {
                        "loc": ["body", "age"],
                        "msg": "Value must be greater than 18",
                        "type": "value_error",
                    }
                ]
            }
        }
    }