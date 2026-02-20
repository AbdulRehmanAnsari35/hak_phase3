from dotenv import load_dotenv
load_dotenv('.env')

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from app.core.security import verify_password

print("Testing database connection...")

with Session(engine) as session:
    print("Session created successfully")
    
    statement = select(User).where(User.email == "test@example.com")
    result = session.exec(statement)
    user = result.first()
    
    if user:
        print(f"User found: {user.email}")
        print(f"User ID: {user.id}")
        password_check = verify_password("test123", user.hashed_password)
        print(f"Password verify: {password_check}")
    else:
        print("User not found")

print("Test completed!")
