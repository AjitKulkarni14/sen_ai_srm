from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db

from app.models.email import Email


router = APIRouter()


@router.get("/api/status/{job_id}")
async def get_job_status(
    job_id: int,
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(Email).where(
            Email.id == job_id
        )
    )

    email = result.scalar_one_or_none()

    if not email:

        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    status = "completed"

    if email.category is None:

        status = "processing"

    return {
        "job_id": job_id,
        "status": status,
        "result": {
            "category": email.category,
            "urgency": email.urgency,
            "requires_human": email.requires_human,
            "confidence": email.confidence
        }
    }