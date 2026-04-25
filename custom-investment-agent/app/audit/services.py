from datetime import datetime

from app.audit.schemas import AuditEvent


class AuditService:
    def __init__(self):
        self.events: list[AuditEvent] = []

    def log(self, event_type: str, payload: dict) -> AuditEvent:
        event = AuditEvent(event_type=event_type, payload=payload, created_at=datetime.utcnow())
        self.events.append(event)
        return event

    def list_events(self) -> list[AuditEvent]:
        return self.events
