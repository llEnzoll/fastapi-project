"""Exception handlers for FastAPI application."""
from datetime import datetime, timezone
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.exceptions.custom_exceptions import CustomExceptionA, CustomExceptionB
from app.schemas.error import ErrorResponse, ValidationErrorResponse, ErrorDetail


def register_exception_handlers(app: FastAPI) -> None:
    """Register all exception handlers for the application.
    
    Args:
        app: FastAPI application instance.
    """
    
    @app.exception_handler(CustomExceptionA)
    async def custom_exception_a_handler(
        request: Request, exc: CustomExceptionA
    ) -> JSONResponse:
        """Handle CustomExceptionA.
        
        Args:
            request: HTTP request.
            exc: Exception instance.
            
        Returns:
            JSONResponse: Error response.
        """
        error_response = ErrorResponse(
            detail=exc.detail,
            status_code=exc.status_code,
            error_type=exc.error_type,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response.model_dump(),
        )
    
    @app.exception_handler(CustomExceptionB)
    async def custom_exception_b_handler(
        request: Request, exc: CustomExceptionB
    ) -> JSONResponse:
        """Handle CustomExceptionB.
        
        Args:
            request: HTTP request.
            exc: Exception instance.
            
        Returns:
            JSONResponse: Error response.
        """
        error_response = ErrorResponse(
            detail=exc.detail,
            status_code=exc.status_code,
            error_type=exc.error_type,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response.model_dump(),
        )
    
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        """Handle validation errors.
        
        Args:
            request: HTTP request.
            exc: Validation exception instance.
            
        Returns:
            JSONResponse: Validation error response.
        """
        errors = []
        for error in exc.errors():
            errors.append(
                ErrorDetail(
                    loc=[str(loc) for loc in error["loc"]],
                    msg=error["msg"],
                    type=error["type"],
                )
            )
        
        return JSONResponse(
            status_code=422,
            content=ValidationErrorResponse(detail=errors).model_dump(),
        )
    
    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        """Handle unexpected exceptions.
        
        Args:
            request: HTTP request.
            exc: Exception instance.
            
        Returns:
            JSONResponse: Error response.
        """
        error_response = ErrorResponse(
            detail="Internal server error",
            status_code=500,
            error_type="internal_server_error",
            timestamp=datetime.now(timezone.utc).isoformat(),
        )
        return JSONResponse(
            status_code=500,
            content=error_response.model_dump(),
        )