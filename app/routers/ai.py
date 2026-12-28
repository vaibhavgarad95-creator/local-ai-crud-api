from app.core.security import verify_api_key
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.ai_conversation import AIConversation
from app.schemas.ai import AIAskRequest, AIAskResponse
from app.services.ollama_service import ask_ollama


router = APIRouter(
    prefix="/ai",
    tags=["AI"],
    dependencies=[Depends(verify_api_key)],
)


# Ask a question to local Ollama AI.
@router.post(
    "/ask",
    response_model=AIAskResponse,
    status_code=status.HTTP_201_CREATED,
)
async def ask_ai(
    request: AIAskRequest,
    db: Session = Depends(get_db),
):
    try:
        answer = await ask_ollama(request.question)

        conversation = AIConversation(
            question=request.question,
            answer=answer,
        )

        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        return conversation

    except RuntimeError as exc:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        )

    except Exception:
        db.rollback()
        raise


# Get all saved AI conversations.
@router.get(
    "/history",
    response_model=list[AIAskResponse],
)
def get_ai_history(db: Session = Depends(get_db)):
    statement = select(AIConversation).order_by(
        AIConversation.id.desc()
    )

    return db.scalars(statement).all()


# Get one saved AI conversation.
@router.get(
    "/history/{conversation_id}",
    response_model=AIAskResponse,
)
def get_ai_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    conversation = db.get(AIConversation, conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI conversation not found",
        )

    return conversation


# Delete one saved AI conversation.
@router.delete("/history/{conversation_id}")
def delete_ai_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    conversation = db.get(AIConversation, conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI conversation not found",
        )

    db.delete(conversation)
    db.commit()

    return {
        "message": "AI conversation deleted successfully"
    }
