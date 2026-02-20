from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from sqlmodel import Session, select
from ...models.todo import Todo, PriorityEnum
from ...schemas.todo import (
    TodoRequest,
    TodoUpdateRequest,
    TodoResponse,
    TodoListResponse,
    TodoSingleResponse,
    TodoCreateResponse,
    SuccessResponse,
)
from ...api.deps import get_db_session, get_current_user_id
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/todos", response_model=TodoCreateResponse, summary="Create a new todo")
async def create_new_todo(
    todo_request: TodoRequest,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """Create a new todo item for the authenticated user."""
    try:
        todo = Todo(
            **todo_request.model_dump(),
            user_id=user_id
        )

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return TodoCreateResponse(
            success=True,
            data=TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ),
            message="Todo created successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating todo: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while creating the todo"
        )


@router.get("/todos", response_model=TodoListResponse, summary="Get user's todos")
async def list_user_todos(
    status_param: Optional[str] = Query(None, alias="status"),
    priority_param: Optional[PriorityEnum] = Query(None, description="Filter by priority"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """Retrieve all todos for the authenticated user."""
    try:
        query = select(Todo).where(Todo.user_id == user_id)

        if status_param:
            if status_param.lower() == "completed":
                query = query.where(Todo.completed == True)
            elif status_param.lower() == "pending":
                query = query.where(Todo.completed == False)

        if priority_param:
            query = query.where(Todo.priority == priority_param)

        query = query.offset(offset).limit(limit).order_by(Todo.created_at.desc())

        todos = db.exec(query).all()

        todo_responses = [
            TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ) for todo in todos
        ]

        return TodoListResponse(
            success=True,
            data=todo_responses,
            message="Todos retrieved successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching todos: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching todos"
        )


@router.get("/todos/{todo_id}", response_model=TodoSingleResponse, summary="Get a specific todo")
async def get_single_todo(
    todo_id: str,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """Retrieve a specific todo by ID."""
    try:
        todo = db.exec(select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)).first()

        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )

        return TodoSingleResponse(
            success=True,
            data=TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ),
            message="Todo retrieved successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching todo: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching the todo"
        )


@router.put("/todos/{todo_id}", response_model=TodoSingleResponse, summary="Update a todo")
async def update_existing_todo(
    todo_id: str,
    todo_update: TodoUpdateRequest,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """Update an existing todo."""
    try:
        todo = db.exec(select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)).first()

        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )

        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(todo, field, value)

        todo.updated_at = datetime.utcnow()
        db.add(todo)
        db.commit()
        db.refresh(todo)

        return TodoSingleResponse(
            success=True,
            data=TodoResponse(
                id=todo.id,
                user_id=todo.user_id,
                title=todo.title,
                description=todo.description,
                completed=todo.completed,
                priority=todo.priority,
                due_date=todo.due_date,
                created_at=todo.created_at,
                updated_at=todo.updated_at
            ),
            message="Todo updated successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating todo: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while updating the todo"
        )


@router.delete("/todos/{todo_id}", response_model=SuccessResponse, summary="Delete a todo")
async def delete_existing_todo(
    todo_id: str,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """Delete a specific todo."""
    try:
        todo = db.exec(select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)).first()

        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )

        db.delete(todo)
        db.commit()

        return SuccessResponse(
            success=True,
            message="Todo deleted successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting todo: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while deleting the todo"
        )
