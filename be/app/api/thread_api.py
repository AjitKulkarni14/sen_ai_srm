from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db

from app.models.thread import Thread
from app.models.email import Email


router = APIRouter()


@router.get("/threads/{contact_email}")
async def get_threads(
    contact_email: str,
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(Thread).where(
            Thread.sender_email == contact_email
        )
    )

    threads = result.scalars().all()

    if not threads:

        raise HTTPException(
            status_code=404,
            detail="No threads found"
        )

    response = []

    for thread in threads:

        email_result = await db.execute(
            select(Email).where(
                Email.thread_id == thread.id
            )
        )

        emails = email_result.scalars().all()

        response.append({
            "thread_id": thread.thread_id,
            "subject": thread.subject,
            "status": thread.status,
            "emails": [
                {
                    "message_id": email.message_id,
                    "sender": email.sender,
                    "subject": email.subject,
                    "body": email.body,
                    "category": email.category,
                    "sentiment_score": email.sentiment_score,
                    "urgency": email.urgency,
                    "timestamp": str(email.timestamp)
                }
                for email in emails
            ]
        })

    return {
        "contact_email": contact_email,
        "threads": response
    }