import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv('backend/.env')

# Set the environment variable before importing modules that depend on settings
os.environ["USE_LOCAL_DB"] = "true"

# Now run the database initialization
from backend.app.core.database import engine
from backend.app.models.todo import Todo
from backend.app.models.user import User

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
        print(f"Using database engine: {engine.url}")
    except Exception as e:
        print(f"Error creating tables: {e}")

if __name__ == "__main__":
    create_tables()