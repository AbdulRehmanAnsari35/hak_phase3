from fastapi import APIRouter, HTTPException, status
from ...schemas.auth import UserCreate, UserResponse

router = APIRouter()

@router.post("/auth/register", response_model=UserResponse)
async def register_user(user_data: UserCreate):
    """
    Minimal register endpoint for testing
    """
    try:
        # Just return a dummy response for now
        return UserResponse(
            id="dummy-id-123",
            email=user_data.email,
            created_at="2026-02-16T01:00:00Z"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during registration: {str(e)}"
        )