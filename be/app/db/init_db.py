from app.db.database import engine, Base

from app.models.contact import Contact
from app.models.thread import Thread
from app.models.email import Email
from app.models.knowledge_chunk import KnowledgeChunk


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)