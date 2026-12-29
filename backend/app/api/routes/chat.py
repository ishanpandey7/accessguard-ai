from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models.conversation import Conversation
from app.models.message import Message

from app.ai_service import ask_ai

from app.api.dependencies.auth import get_current_user

from app.rag import search_documents


router = APIRouter()


@router.post("/chat")
def chat(
    prompt: str,
    conversation_id: int = None,
    current_user=Depends(get_current_user)
):

    db: Session = SessionLocal()

    # EXISTING CONVERSATION
    if conversation_id:

        conversation = db.query(
            Conversation
        ).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == current_user["user_id"]
        ).first()

    # NEW CONVERSATION
    else:

        conversation = Conversation(
            title=prompt[:30],
            user_id=current_user["user_id"]
        )

        db.add(conversation)

        db.commit()

        db.refresh(conversation)

    conversation_id = conversation.id

    # SAVE USER MESSAGE
    user_message = Message(
        role="user",
        content=prompt,
        conversation_id=conversation_id
    )

    db.add(user_message)

    db.commit()

    # =========================
    # RAG DOCUMENT SEARCH
    # =========================

    context = search_documents(prompt)

    # =========================
    # CONVERSATION MEMORY
    # =========================

    previous_messages = db.query(
        Message
    ).filter(
        Message.conversation_id == conversation_id
    ).all()

    memory = ""

    for msg in previous_messages:

        memory += f"{msg.role}: {msg.content}\n"

    # =========================
    # FINAL PROMPT
    # =========================

    full_prompt = f"""
You are a helpful AI assistant.

Use:
1. Previous conversation memory
2. Retrieved document context

to answer accurately.

Conversation Memory:
{memory}

Document Context:
{context}

Current User Question:
{prompt}
"""

    # =========================
    # AI RESPONSE
    # =========================

    ai_response = ask_ai(full_prompt)

    # SAVE AI MESSAGE
    assistant_message = Message(
        role="assistant",
        content=ai_response,
        conversation_id=conversation_id
    )

    db.add(assistant_message)

    db.commit()

    db.close()

    return {
        "response": ai_response,
        "conversation_id": conversation_id
    }
