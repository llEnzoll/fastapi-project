"""Custom exceptions package."""
from app.exceptions.custom_exceptions import CustomExceptionA, CustomExceptionB
from app.exceptions.handlers import register_exception_handlers

__all__ = [
    "CustomExceptionA",
    "CustomExceptionB",
    "register_exception_handlers",
]