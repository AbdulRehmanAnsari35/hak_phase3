from sqlmodel import create_engine, Session
from .config import settings
from typing import Generator
import os

# Create the database engine
# Use SQLite for local development/testing if NEON_DB_URL is not accessible
if os.getenv("USE_LOCAL_DB", "false").lower() == "true":
    engine = create_engine("sqlite:///./test.db", echo=False)
else:
    engine = create_engine(settings.NEON_DB_URL, echo=False)


def get_session() -> Generator[Session, None, None]:
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()