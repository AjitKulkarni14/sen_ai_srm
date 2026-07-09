from fastapi import APIRouter, Depends
from fastapi import Query

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.db.session import get_db

from app.models.email import Email

from app.rag.faiss_store import search

router = APIRouter()

@router.get("/analytics/category-breakdown")
async def category_breakdown(
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(
            Email.category,
            func.count()
        )
        .group_by(Email.category)
    )

    rows = result.all()

    breakdown = {}

    for category, count in rows:

        breakdown[category or "Unknown"] = count

    return {
        "category_breakdown": breakdown
    }

@router.get("/rag/search")
async def rag_search(
    q: str = Query(...)
):

    results = search(q)

    return {
        "query": q,
        "results": results
    }