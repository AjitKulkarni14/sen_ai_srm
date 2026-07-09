from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.db.database import Base


class Thread(Base):
    __tablename__ = "threads"

    id = Column(Integer, primary_key=True, index=True)

    thread_id = Column(String, unique=True, nullable=False)

    subject = Column(String)

    sender_email = Column(String)

    status = Column(String, default="Open")

    first_seen_at = Column(DateTime, default=datetime.utcnow)

    last_updated_at = Column(DateTime, default=datetime.utcnow)