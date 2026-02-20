import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv('backend/.env')

# Set the environment variable before importing modules that depend on settings
os.environ["USE_LOCAL_DB"] = "true"

from backend.app.core.database import engine
from sqlmodel import Session
from backend.app.models.user import User
import uuid

def create_test_user():
    """Create a test user in the local database"""
    print("Creating a test user in local database...")
    try:
        with Session(engine) as session:
            # Create a test user
            test_user = User(
                id=str(uuid.uuid4()),  # Generate a UUID for the user
                email="test@example.com"
            )
            
            session.add(test_user)
            session.commit()
            session.refresh(test_user)
            
            print(f"Test user created successfully with ID: {test_user.id}")
            return test_user.id
    except Exception as e:
        print(f"Error creating test user: {e}")
        return None

if __name__ == "__main__":
    user_id = create_test_user()
    if user_id:
        print(f"You can use this user ID to create a JWT token: {user_id}")