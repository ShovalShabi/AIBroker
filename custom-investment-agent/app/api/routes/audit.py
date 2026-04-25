from fastapi import APIRouter

from app.api.routes.paper_trading import audit_service

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/logs")
def get_logs() -> dict:
    return {"logs": [e.model_dump() for e in audit_service.list_events()]}
