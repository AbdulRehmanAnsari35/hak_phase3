from dotenv import load_dotenv
load_dotenv('.env')

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from app.core.security import verify_password, get_password_hash
import time

print("Testing password hashing...")
start = time.time()
hashed = get_password_hash("test123")
end = time.time()
print(f"Password hashing took {end - start:.2f} seconds")
print(f"Hash: {hashed[:30]}...")

print("\nTesting password verification...")
start = time.time()
result = verify_password("test123", hashed)
end = time.time()
print(f"Password verification took {end - start:.2f} seconds")
print(f"Result: {result}")

print("\nTesting database query...")
start = time.time()
with Session(engine) as session:
    statement = select(User).where(User.email == "test@example.com")
    user = session.exec(statement).first()
    if user:
        print(f"User found: {user.email}")
        print(f"Verifying password...")
        verify_result = verify_password("test123", user.hashed_password)
        print(f"Password match: {verify_result}")
    else:
        print("User not found")
end = time.time()
print(f"Database query took {end - start:.2f} seconds")
