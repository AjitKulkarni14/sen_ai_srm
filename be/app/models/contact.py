from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.db.database import Base


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, nullable=False)
    name = Column(String)

    company = Column(String)

    status = Column(String, default="Active")

    account_value = Column(Float, default=0)

    churn_risk_score = Column(Float, default=0)

    created_at = Column(DateTime, default=datetime.utcnow)