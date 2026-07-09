from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.db.session import get_db

from app.models.email import Email


router = APIRouter()

@router.get("/dashboard/stats")
async def dashboard_stats(
    db: AsyncSession = Depends(get_db)
):

    total_emails = await db.scalar(
        select(func.count()).select_from(Email)
    )

    spam_count = await db.scalar(
        select(func.count()).where(
            Email.is_spam == True
        )
    )

    security_count = await db.scalar(
        select(func.count()).where(
            Email.is_security == True
        )
    )

    complaint_count = await db.scalar(
        select(func.count()).where(
            Email.category == "Complaint"
        )
    )

    critical_count = await db.scalar(
        select(func.count()).where(
            Email.urgency == "Critical"
        )
    )

    avg_sentiment = await db.scalar(
        select(func.avg(Email.sentiment_score))
    )

    return {
        "total_emails": total_emails,
        "spam_emails": spam_count,
        "security_incidents": security_count,
        "complaints": complaint_count,
        "critical_cases": critical_count,
        "average_sentiment": round(avg_sentiment or 0, 2)
    }