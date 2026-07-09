from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db

from app.models.email import Email

from app.rag.faiss_store import search


router = APIRouter()


@router.post("/agent/dry-run/{email_id}")
async def agent_dry_run(
    email_id: int,
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(Email).where(
            Email.id == email_id
        )
    )

    email = result.scalar_one_or_none()

    if not email:

        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )

    query_text = f"""
    Subject: {email.subject}

    Body:
    {email.body}
    """

    rag_results = search(query_text)

    thoughts = []

    actions = []

    thoughts.append(
        f"Detected category: {email.category}"
    )

    thoughts.append(
        f"Detected urgency: {email.urgency}"
    )

    if rag_results:

        thoughts.append(
            "Retrieved relevant company policies"
        )

        actions.append(
            "search_knowledge_base"
        )

    if email.is_spam:

        actions.append(
            "mark_as_spam"
        )

    elif email.is_security:

        actions.append(
            "escalate_security_team"
        )

    elif email.requires_human:

        actions.append(
            "escalate_to_human"
        )

    else:

        actions.append(
            "auto_generate_reply"
        )

    return {
        "email_id": email.id,
        "subject": email.subject,
        "category": email.category,
        "thoughts": thoughts,
        "actions": actions,
        "rag_results": rag_results
    }