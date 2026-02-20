from sqlmodel import select
from ..models.user import User
from ..core.security import get_password_hash, verify_password
from sqlmodel import Session
from typing import Optional
import uuid
from datetime import datetime


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get a user by email"""
    try:
        statement = select(User).where(User.email == email)
        result = db.exec(statement)
        user = result.first()
        return user
    except Exception as e:
        print(f"Error fetching user by email: {e}")
        return None


def create_user(db: Session, user: User, password: str) -> User:
    """Create a new user with hashed password"""
    try:
        # Hash the password
        hashed_password = get_password_hash(password)

        # Generate a unique ID for the user
        user.id = str(uuid.uuid4())
        user.hashed_password = hashed_password

        # Add the user to the database
        db.add(user)
        db.commit()
        db.refresh(user)

        return user
    except Exception as e:
        db.rollback()
        raise e


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    """Authenticate a user by email and password"""
    try:
        user = get_user_by_email(db, email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
    except Exception as e:
        print(f"Error authenticating user: {e}")
        return None