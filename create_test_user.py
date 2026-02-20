from dotenv import load_dotenv
import os
import sys

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Load environment variables from .env file
load_dotenv('backend/.env')

from backend.app.core.database import engine
from sqlmodel import Session
from backend.app.models.user import User
from backend.app.core.security import get_password_hash
import uuid

def create_test_user():
    """Create a test user in the database"""
    print("Creating a test user...")
    try:
        with Session(engine) as session:
            # Check if user already exists
            existing_user = session.query(User).filter(User.email == "test@example.com").first()
            if existing_user:
                print(f"User already exists with ID: {existing_user.id}")
                return existing_user.id
            
            # Create a test user with hashed password
            test_user = User(
                id=str(uuid.uuid4()),  # Generate a UUID for the user
                email="test@example.com",
                hashed_password=get_password_hash("test123")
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
        print(f"Test user created successfully!")
        print(f"Email: test@example.com")
        print(f"Password: test123")
        print(f"User ID: {user_id}")