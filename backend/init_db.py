from dotenv import load_dotenv
load_dotenv('.env')

from sqlmodel import SQLModel, create_engine, Session, select
from app.core.database import engine
from app.models.user import User
from app.models.todo import Todo
from app.core.security import get_password_hash
import uuid

print("Creating database tables...")

# Create all tables
SQLModel.metadata.create_all(engine)
print("Tables created successfully!")

# Create a test user
print("Creating test user...")
with Session(engine) as session:
    # Check if user already exists
    statement = select(User).where(User.email == "test@example.com")
    user = session.exec(statement).first()
    
    if not user:
        user = User(
            id=str(uuid.uuid4()),
            email="test@example.com",
            hashed_password=get_password_hash("test123")
        )
        session.add(user)
        session.commit()
        print(f"Test user created: {user.email}")
    else:
        print(f"Test user already exists: {user.email}")

print("Database initialized!")
