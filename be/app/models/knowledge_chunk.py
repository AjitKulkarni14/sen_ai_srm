from sqlalchemy import Column, Integer, Text, String
from pgvector.sqlalchemy import Vector

from app.db.database import Base


class KnowledgeChunk(Base):

    __tablename__ = "knowledge_chunks"

    id = Column(Integer, primary_key=True)

    source_doc = Column(String)

    chunk_text = Column(Text)

    embedding = Column(Vector(384))