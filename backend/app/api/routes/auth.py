from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from datetime import timedelta
from ...models.user import User
from ...schemas.auth import UserCreate, UserLogin, UserResponse, TokenResponse
from ...api.deps import get_db_session
from ...core.security import create_access_token, verify_password, get_password_hash
from ...core.config import settings
import logging
import uuid

# Set up logging
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/auth/register", response_model=TokenResponse, summary="Register a new user", description="Creates a new user account and returns authentication token")
async def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db_session)
):
    """Register a new user account."""
    try:
        logger.info(f"Registering new user with email: {user_data.email}")

        # Check if user already exists
        existing_user = db.exec(select(User).where(User.email == user_data.email)).first()
        if existing_user:
            logger.warning(f"Registration attempted with existing email: {user_data.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A user with this email already exists"
            )

        # Create new user
        user = User(
            id=str(uuid.uuid4()),
            email=user_data.email,
            hashed_password=get_password_hash(user_data.password)
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        logger.info(f"User registered successfully with ID: {user.id}")

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"userId": user.id},
            expires_delta=access_token_expires
        )

        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse(
                id=user.id,
                email=user.email,
                created_at=user.created_at
            )
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error registering user {user_data.email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during registration"
        )


@router.post("/auth/login", response_model=TokenResponse, summary="Login user", description="Authenticate user and return JWT token")
async def login_user(
    user_data: UserLogin,
    db: Session = Depends(get_db_session)
):
    """Authenticate user and return JWT token."""
    try:
        logger.info(f"Login attempt for user: {user_data.email}")

        # Find user
        user = db.exec(select(User).where(User.email == user_data.email)).first()
        
        if not user or not verify_password(user_data.password, user.hashed_password):
            logger.warning(f"Failed login attempt for user: {user_data.email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"userId": user.id},
            expires_delta=access_token_expires
        )

        logger.info(f"User {user.id} logged in successfully")

        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse(
                id=user.id,
                email=user.email,
                created_at=user.created_at
            )
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during login for user {user_data.email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during login"
        )