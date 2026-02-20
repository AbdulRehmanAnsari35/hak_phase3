from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime
from ..models.todo import PriorityEnum


class TodoRequest(BaseModel):
    title: str
    description: Optional[str] = None
    completed: Optional[bool] = False
    priority: Optional[PriorityEnum] = PriorityEnum.medium
    due_date: Optional[datetime] = None

    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Title must not be empty')
        if len(v) > 255:
            raise ValueError('Title must be at most 255 characters')
        return v.strip()

    @field_validator('description')
    @classmethod
    def validate_description(cls, v):
        if v and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v


class TodoUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[PriorityEnum] = None
    due_date: Optional[datetime] = None

    @field_validator('title', mode='before')
    @classmethod
    def validate_title_update(cls, v):
        if v is not None:
            if not v or len(v.strip()) == 0:
                raise ValueError('Title must not be empty')
            if len(v) > 255:
                raise ValueError('Title must be at most 255 characters')
            return v.strip()
        return v

    @field_validator('description', mode='before')
    @classmethod
    def validate_description_update(cls, v):
        if v is not None and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v


class TodoResponse(BaseModel):
    id: str
    user_id: str
    title: str
    description: Optional[str]
    completed: bool
    priority: PriorityEnum
    due_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime


class TodoListResponse(BaseModel):
    success: bool
    data: list[TodoResponse]
    message: str


class TodoSingleResponse(BaseModel):
    success: bool
    data: TodoResponse
    message: str


class TodoCreateResponse(BaseModel):
    success: bool
    data: TodoResponse
    message: str


class SuccessResponse(BaseModel):
    success: bool
    data: Optional[object] = None
    message: str


class ErrorResponse(BaseModel):
    success: bool
    error: str
    message: str