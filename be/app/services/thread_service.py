from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.email import Email
from app.models.thread import Thread


async def get_thread_history(db, thread_id: str):

    query = await db.execute(
        select(Email)
        .join(Thread, Email.thread_id == Thread.id)
        .where(Thread.thread_id == thread_id)
        .order_by(Email.timestamp.asc())
    )

    emails = query.scalars().all()

    history = []

    for email in emails:
        history.append({
            "sender": email.sender,
            "subject": email.subject,
            "body": email.body,
            "timestamp": str(email.timestamp)
        })

    return history