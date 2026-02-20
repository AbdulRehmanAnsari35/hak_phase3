from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel


class UserBase(BaseModel):
    email: str


class UserCreate(UserBase):
    password: str


class UserLogin(UserBase):
    password: str


class UserResponse(UserBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class TokenData(BaseModel):
    user_id: Optional[str] = None


# Chat-related schemas
class ChatMessage(BaseModel):
    message: str


class ChatAction(BaseModel):
    type: str  # e.g., "create_todo", "update_todo", "delete_todo"
    data: dict  # Additional data for the action


class ChatResponse(BaseModel):
    response: str
    action: Optional[ChatAction] = None
    taskId: Optional[str] = None