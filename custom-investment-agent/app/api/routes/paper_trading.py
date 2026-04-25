from fastapi import APIRouter

from app.audit.services import AuditService
from app.broker.simulator import SimulatorBrokerClient
from app.risk.engine import RiskEngine
from app.risk.schemas import PortfolioSnapshot, TradeProposalInput

router = APIRouter()
audit_service = AuditService()
broker = SimulatorBrokerClient()
risk_engine = RiskEngine(whitelist={"AAPL", "MSFT", "SPY"})


@router.post("/validate")
def validate(req: TradeProposalInput) -> dict:
    decision = risk_engine.validate(req, PortfolioSnapshot(total_value=0, current_allocations={}))
    audit_service.log("risk_validation", {"proposal": req.model_dump(), "decision": decision.model_dump()})
    return decision.model_dump()


@router.post("/execute-simulated")
def execute_simulated(req: TradeProposalInput) -> dict:
    decision = risk_engine.validate(req, PortfolioSnapshot(total_value=0, current_allocations={}))
    if not decision.approved:
        audit_service.log("trade_rejected", {"proposal": req.model_dump(), "decision": decision.model_dump()})
        return {"status": "rejected", "decision": decision.model_dump()}

    trade = broker.place_paper_order(req)
    audit_service.log("paper_trade_executed", trade)
    return {"status": "executed", "trade": trade, "queued": decision.queued}


@router.get("/audit/logs")
def logs() -> dict:
    return {"logs": [e.model_dump() for e in audit_service.list_events()]}
