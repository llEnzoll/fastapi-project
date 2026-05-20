"""User routes for registration and management."""
from fastapi import APIRouter, HTTPException, status, Request
from app.schemas.user import UserCreate, UserResponse
from app.exceptions.custom_exceptions import CustomExceptionA, CustomExceptionB
from app.schemas.error import ErrorResponse

router = APIRouter(
    prefix="/api/v1/users",
    tags=["Users"],
)

# In-memory user storage for demonstration
users_db = {}


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Register a new user with validation",
    responses={
        400: {"model": ErrorResponse, "description": "Validation error"},
        422: {"description": "Validation Error"},
    },
)
async def register_user(user_data: UserCreate) -> UserResponse:
    """Register a new user.
    
    Args:
        user_data: User registration data.
        
    Returns:
        UserResponse: Registered user data.
        
    Raises:
        HTTPException: If username or email already exists.
    """
    # Check for existing username
    for user in users_db.values():
        if user["username"] == user_data.username:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered",
            )
        if user["email"] == user_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
    
    # Create user
    user_id = len(users_db) + 1
    user_dict = user_data.model_dump()
    user_dict["id"] = user_id
    users_db[user_id] = user_dict
    
    return UserResponse(**user_dict)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary="Get user by ID",
    description="Retrieve a user by their ID",
    responses={
        404: {"model": ErrorResponse, "description": "User not found"},
    },
)
async def get_user(user_id: int) -> UserResponse:
    """Get a user by ID.
    
    Args:
        user_id: User identifier.
        
    Returns:
        UserResponse: User data.
        
    Raises:
        HTTPException: If user not found.
    """
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    return UserResponse(**user)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a user",
    description="Delete a user by their ID",
    responses={
        404: {"model": ErrorResponse, "description": "User not found"},
    },
)
async def delete_user(user_id: int) -> None:
    """Delete a user.
    
    Args:
        user_id: User identifier.
        
    Raises:
        HTTPException: If user not found.
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    del users_db[user_id]


@router.get(
    "/exception/a",
    status_code=status.HTTP_400_BAD_REQUEST,
    summary="Trigger CustomExceptionA",
    description="Endpoint that triggers CustomExceptionA",
    responses={
        418: {"model": ErrorResponse, "description": "I'm a teapot"},
    },
)
async def trigger_exception_a():
    """Endpoint that triggers CustomExceptionA.
    
    Raises:
        CustomExceptionA: Always raised for demonstration.
    """
    raise CustomExceptionA("This is CustomExceptionA - I'm a teapot!")


@router.get(
    "/exception/b",
    status_code=status.HTTP_400_BAD_REQUEST,
    summary="Trigger CustomExceptionB",
    description="Endpoint that triggers CustomExceptionB",
    responses={
        451: {"model": ErrorResponse, "description": "Unavailable For Legal Reasons"},
    },
)
async def trigger_exception_b():
    """Endpoint that triggers CustomExceptionB.
    
    Raises:
        CustomExceptionB: Always raised for demonstration.
    """
    raise CustomExceptionB("This is CustomExceptionB - Unavailable for legal reasons")