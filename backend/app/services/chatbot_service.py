from typing import Optional
from dataclasses import dataclass
from sqlmodel import Session
import re


@dataclass
class ChatResult:
    response_text: str
    action: Optional[dict] = None
    task_id: Optional[str] = None


async def process_chat_message(message: str, user_id: str, db: Session) -> ChatResult:
    """
    Process a chat message and determine appropriate response and action
    """
    message_lower = message.lower().strip()
    
    # Handle different types of commands
    if any(word in message_lower for word in ["add", "create", "new", "make"]):
        # Extract task description from message
        # Look for phrases like "add 'task description'" or "create 'task description'"
        task_match = re.search(r"(?:add|create|new|make)\s+(?:a\s+|an\s+|the\s+)?(.+)", message_lower)
        task_description = task_match.group(1).strip() if task_match else message
        
        # Clean up the task description
        task_description = task_description.replace("task", "").strip()
        
        return ChatResult(
            response_text=f"I'll create a task for '{task_description}'",
            action={
                "type": "create_todo",
                "data": {"title": task_description.title()}
            }
        )
    
    elif any(word in message_lower for word in ["complete", "done", "finish", "mark"]):
        # Handle completion of tasks
        # Look for task IDs or keywords to identify which task to complete
        task_id_match = re.search(r"\b(\d+)\b", message)
        task_id = task_id_match.group(1) if task_id_match else None
        
        if task_id:
            return ChatResult(
                response_text=f"I'll mark task #{task_id} as complete",
                action={
                    "type": "update_todo",
                    "data": {"id": task_id, "completed": True}
                },
                task_id=task_id
            )
        else:
            return ChatResult(
                response_text="Which task would you like to mark as complete? Please specify the task number."
            )
    
    elif any(word in message_lower for word in ["delete", "remove", "cancel"]):
        # Handle deletion of tasks
        task_id_match = re.search(r"\b(\d+)\b", message)
        task_id = task_id_match.group(1) if task_id_match else None
        
        if task_id:
            return ChatResult(
                response_text=f"I'll delete task #{task_id}",
                action={
                    "type": "delete_todo",
                    "data": {"id": task_id}
                },
                task_id=task_id
            )
        else:
            return ChatResult(
                response_text="Which task would you like to delete? Please specify the task number."
            )
    
    elif any(word in message_lower for word in ["list", "show", "view", "all"]):
        # Handle request to view tasks
        return ChatResult(
            response_text="I'll show you your tasks.",
            action={
                "type": "list_todos",
                "data": {}
            }
        )
    
    elif any(word in message_lower for word in ["help", "what", "how"]):
        # Handle help requests
        return ChatResult(
            response_text=(
                "I can help you manage your tasks! You can ask me to:\n"
                "- Add/create a new task\n"
                "- Mark a task as complete\n"
                "- Delete/remove a task\n"
                "- Show/list your tasks\n"
                "Try saying something like 'Add a task to buy groceries'"
            )
        )
    
    else:
        # Default response for unrecognized commands
        return ChatResult(
            response_text=(
                f"I received your message: '{message}'. "
                "I can help you manage your tasks. Try asking me to add, complete, or list your tasks."
            )
        )