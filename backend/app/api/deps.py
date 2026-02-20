from sqlmodel import Session
from fastapi import Depends
from ..core.database import engine
from ..core.security import get_current_user


def get_db_session() -> Session:
    """Get a database session"""
    db = Session(engine)
    return db


async def get_current_user_id(user_id: str = Depends(get_current_user)) -> str:
    return user_id