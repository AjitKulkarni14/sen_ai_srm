from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db

from app.schemas.email_schema import EmailIngest

from app.models.thread import Thread
from app.models.email import Email

from app.services.heuristic_services import run_heuristics

from app.services.thread_service import get_thread_history
from app.services.llm_service import classify_email

from app.rag.faiss_store import search


router = APIRouter()


@router.post("/api/ingest")
async def ingest_email(
    payload: EmailIngest,
    db: AsyncSession = Depends(get_db)
):

    # CHECK DUPLICATE MESSAGE ID
    existing_email = await db.execute(
        select(Email).where(
            Email.message_id == payload.message_id
        )
    )

    existing_email = existing_email.scalar_one_or_none()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Duplicate message_id detected"
        )

    # FIND THREAD
    existing_thread = await db.execute(
        select(Thread).where(
            Thread.thread_id == payload.thread_id
        )
    )

    existing_thread = existing_thread.scalar_one_or_none()

    # CREATE THREAD IF NOT EXISTS
    if not existing_thread:

        new_thread = Thread(
            thread_id=payload.thread_id,
            subject=payload.subject,
            sender_email=payload.sender
        )

        db.add(new_thread)

        await db.commit()
        
        await db.refresh(new_thread)

        thread = new_thread

    else:
        thread = existing_thread

    heuristic_result = run_heuristics(
        payload.subject,
        payload.body,
        payload.sender
    )
    # print("HEURISTIC RESULT:", heuristic_result)

    # STORE EMAIL
    new_email = Email(
        message_id=payload.message_id,
        sender=payload.sender,
        subject=payload.subject,
        body=payload.body,
        timestamp=payload.timestamp,
        thread_id=thread.id,
        urgency=heuristic_result["urgency"],

        priority_score=heuristic_result["priority_score"],

        is_spam=heuristic_result["is_spam"],

        is_security=heuristic_result["is_security"],

        is_internal=heuristic_result["is_internal"]
    )

    query_text = f"""
        Subject: {payload.subject}

        Body:
        {payload.body}
    """

    rag_chunks = search(query_text)

    print(rag_chunks)

    # SKIP LLM FOR SPAM
    if heuristic_result["is_spam"]:
        # print("SPAM BRANCH HIT")
        classification = {
            "category": "Spam",
            "sentiment": "Neutral",
            "sentiment_score": 0,
            "urgency": "Low",
            "requires_human": False,
            "escalation_reason": "",
            "suggested_reply": "",
            "confidence": 1.0
        }

    # SECURITY THREATS
    elif heuristic_result["is_security"]:
        # print("secure BRANCH HIT")
        classification = {
            "category": "Security",
            "sentiment": "Negative",
            "sentiment_score": -1.0,
            "urgency": "Critical",
            "requires_human": True,
            "escalation_reason": "Security threat detected",
            "suggested_reply": "",
            "confidence": 1.0
        }

    # NORMAL LLM FLOW
    else:
        # print("else BRANCH HIT")
        thread_history = await get_thread_history(
            db,
            payload.thread_id
        )

        classification = await classify_email(
            thread_history,rag_chunks
        )

    new_email.category = classification["category"]

    new_email.sentiment_score = classification["sentiment_score"]

    new_email.urgency = classification["urgency"]

    new_email.requires_human = classification["requires_human"]

    new_email.confidence = classification["confidence"]

    db.add(new_email)
    await db.commit()
    await db.refresh(new_email)

    return {
        "message": "Email ingested successfully",
        "heuristics": heuristic_result,
        "classification" : classification
    }