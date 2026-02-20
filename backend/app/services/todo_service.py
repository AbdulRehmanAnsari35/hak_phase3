import logging
from sqlmodel import Session, select
from typing import List, Optional
from ..models.todo import Todo, PriorityEnum
from ..schemas.todo import TodoUpdateRequest
from datetime import datetime


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_todo(db: Session, todo: Todo) -> Todo:
    """Create a new todo item"""
    try:
        todo.created_at = datetime.utcnow()
        todo.updated_at = datetime.utcnow()
        db.add(todo)
        db.commit()
        db.refresh(todo)
        logger.info(f"Created todo with ID: {todo.id}")
        return todo
    except Exception as e:
        logger.error(f"Error creating todo: {str(e)}")
        db.rollback()
        raise


def get_user_todos(
    db: Session,
    user_id: str,
    completed: Optional[bool] = None,
    priority: Optional[PriorityEnum] = None,
    limit: int = 50,
    offset: int = 0
) -> List[Todo]:
    """Get all todos for a specific user with optional filters"""
    try:
        query = select(Todo).where(Todo.user_id == user_id)

        if completed is not None:
            query = query.where(Todo.completed == completed)

        if priority is not None:
            query = query.where(Todo.priority == priority)

        query = query.offset(offset).limit(limit).order_by(Todo.created_at.desc())

        result = db.exec(query)
        todos = result.all()
        logger.info(f"Fetched {len(todos)} todos for user {user_id}")
        return todos
    except Exception as e:
        logger.error(f"Error fetching todos for user {user_id}: {str(e)}")
        raise


def get_todo_by_id(db: Session, todo_id: str, user_id: str) -> Optional[Todo]:
    """Get a specific todo by ID for a specific user"""
    try:
        query = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        result = db.exec(query)
        todo = result.first()
        if todo:
            logger.info(f"Fetched todo {todo_id} for user {user_id}")
        else:
            logger.info(f"Todo {todo_id} not found for user {user_id}")
        return todo
    except Exception as e:
        logger.error(f"Error fetching todo {todo_id} for user {user_id}: {str(e)}")
        raise


def update_todo(
    db: Session,
    todo_id: str,
    user_id: str,
    todo_update: TodoUpdateRequest
) -> Optional[Todo]:
    """Update a specific todo by ID for a specific user"""
    try:
        query = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        result = db.exec(query)
        todo = result.first()

        if not todo:
            logger.warning(f"Attempt to update non-existent todo {todo_id} for user {user_id}")
            return None

        # Update only the fields that are provided in the request
        update_data = todo_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(todo, field, value)

        todo.updated_at = datetime.utcnow()
        db.add(todo)
        db.commit()
        db.refresh(todo)
        logger.info(f"Updated todo {todo_id} for user {user_id}")
        return todo
    except Exception as e:
        logger.error(f"Error updating todo {todo_id} for user {user_id}: {str(e)}")
        db.rollback()
        raise


def delete_todo(db: Session, todo_id: str, user_id: str) -> bool:
    """Delete a specific todo by ID for a specific user"""
    try:
        query = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        result = db.exec(query)
        todo = result.first()

        if not todo:
            logger.warning(f"Attempt to delete non-existent todo {todo_id} for user {user_id}")
            return False

        db.delete(todo)
        db.commit()
        logger.info(f"Deleted todo {todo_id} for user {user_id}")
        return True
    except Exception as e:
        logger.error(f"Error deleting todo {todo_id} for user {user_id}: {str(e)}")
        db.rollback()
        raise