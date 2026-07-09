from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Float,
    Boolean,
    DateTime,
    ForeignKey,
)

from datetime import datetime

from app.db.database import Base


class Email(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)

    thread_id = Column(Integer, ForeignKey("threads.id"))

    message_id = Column(String, unique=True, nullable=False)

    sender = Column(String, nullable=False)

    subject = Column(String)

    body = Column(Text)

    timestamp = Column(DateTime(timezone=True), default=datetime.utcnow)

    category = Column(String, default="Other")

    sentiment_score = Column(Float, default=0)

    urgency = Column(String, default="Low")

    requires_human = Column(Boolean, default=False)

    confidence = Column(Float, default=0)

    status = Column(String, default="Received")

    priority_score = Column(Float, default=0)

    is_spam = Column(Boolean, default=False)

    is_security = Column(Boolean, default=False)

    is_internal = Column(Boolean, default=False)