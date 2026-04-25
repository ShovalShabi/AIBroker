from datetime import datetime

from pydantic import BaseModel


class AuditEvent(BaseModel):
    event_type: str
    payload: dict
    created_at: datetime
