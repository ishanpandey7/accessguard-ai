from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models.conversation import Conversation
from app.models.message import Message

from app.api.dependencies.auth import get_current_user

router = APIRouter()


@router.get("/conversations")
def get_conversations(
    current_user=Depends(get_current_user)
):

    db: Session = SessionLocal()

    conversations = db.query(
        Conversation
    ).filter(
        Conversation.user_id == current_user["user_id"]
    ).all()

    result = []

    for conversation in conversations:

        result.append({
            "id": conversation.id,
            "title": conversation.title
        })

    db.close()

    return result


@router.get("/messages/{conversation_id}")
def get_messages(
    conversation_id: int,
    current_user=Depends(get_current_user)
):

    db: Session = SessionLocal()

    messages = db.query(
        Message
    ).join(
        Conversation
    ).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user["user_id"]
    ).all()

    result = []

    for message in messages:

        result.append({
            "role": message.role,
            "content": message.content
        })

    db.close()

    return result
