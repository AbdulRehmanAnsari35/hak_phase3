from dotenv import load_dotenv
load_dotenv('.env')

from sqlmodel import Session, select
from app.core.database import engine
from app.models.user import User
from app.core.security import get_password_hash

print("Updating test user password...")
with Session(engine) as session:
    statement = select(User).where(User.email == "test@example.com")
    user = session.exec(statement).first()
    
    if user:
        new_hash = get_password_hash("test123")
        user.hashed_password = new_hash
        session.add(user)
        session.commit()
        print(f"Password updated for {user.email}")
        print(f"New hash: {new_hash}")
    else:
        print("User not found")

print("Done!")
