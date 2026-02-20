from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv('backend/.env')

from backend.app.core.database import engine
from backend.app.models.todo import Todo
from backend.app.models.user import User  # Import all models to register them

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    try:
        # Import all models to ensure they're registered with SQLModel
        from backend.app.models.todo import Todo
        from backend.app.models.user import User
        
        # Create all tables
        from sqlmodel import SQLModel
        SQLModel.metadata.create_all(bind=engine)
        print("Database tables created successfully!")
    except Exception as e:
        print(f"Error creating tables: {e}")

if __name__ == "__main__":
    create_tables()