from pydantic import BaseModel
from datetime import datetime


class EmailIngest(BaseModel):
    message_id: str
    thread_id: str
    sender: str
    subject: str
    body: str
    timestamp: datetime