import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv('backend/.env')

# Set the environment variable before importing modules that depend on settings
os.environ["USE_LOCAL_DB"] = "true"

from backend.app.core.database import engine
from backend.app.models.todo import Todo
from backend.app.models.user import User

def recreate_tables():
    """Drop and recreate all database tables"""
    print("Dropping and recreating database tables...")
    try:
        # Import all models to ensure they're registered with SQLModel
        from backend.app.models.todo import Todo
        from backend.app.models.user import User
        
        # Drop all tables first
        from sqlmodel import SQLModel
        SQLModel.metadata.drop_all(bind=engine)
        
        # Create all tables
        SQLModel.metadata.create_all(bind=engine)
        print("Database tables recreated successfully!")
        print(f"Using database engine: {engine.url}")
    except Exception as e:
        print(f"Error recreating tables: {e}")

if __name__ == "__main__":
    recreate_tables()