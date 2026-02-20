import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv('backend/.env')

# Set the environment variable before importing modules that depend on settings
os.environ["USE_LOCAL_DB"] = "true"

from backend.app.core.database import engine
from sqlmodel import Session
from backend.app.services.user_service import get_user_by_email
from backend.app.models.user import User

def test_user_operations():
    print("Testing user operations...")
    
    # Test creating a user directly
    print("\n1. Creating a test user directly...")
    try:
        with Session(engine) as session:
            # Create a test user with the new schema
            user = User(
                id="test-user-id-123",
                email="test@example.com",
                hashed_password="hashed_password_here"
            )
            
            session.add(user)
            session.commit()
            print("User created successfully")
    except Exception as e:
        print(f"Error creating user: {e}")
    
    # Test retrieving the user
    print("\n2. Retrieving the test user...")
    try:
        with Session(engine) as session:
            user = get_user_by_email(session, "test@example.com")
            if user:
                print(f"User retrieved successfully: {user.email}, ID: {user.id}")
                print(f"Has hashed_password: {hasattr(user, 'hashed_password')}")
                print(f"Hashed password value: {getattr(user, 'hashed_password', 'NOT FOUND')}")
            else:
                print("User not found")
    except Exception as e:
        print(f"Error retrieving user: {e}")

if __name__ == "__main__":
    test_user_operations()