from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Dict, Any
from ...schemas.auth import ChatMessage, ChatResponse, ChatAction
from ...api.deps import get_db_session, get_current_user_id
from ...services.chatbot_service import process_chat_message

router = APIRouter()

@router.post("/api/chatbot/message", response_model=ChatResponse)
async def process_chat_message_endpoint(
    chat_data: ChatMessage,
    db: Session = Depends(get_db_session),
    user_id: str = Depends(get_current_user_id)
):
    """
    Process a chat message and return a response with potential actions
    """
    try:
        # Process the chat message
        response = await process_chat_message(chat_data.message, user_id, db)
        
        return ChatResponse(
            response=response.response_text,
            action=response.action,
            taskId=response.task_id
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred processing the chat message: {str(e)}"
        )