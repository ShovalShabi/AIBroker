from datetime import datetime

import pytest

from app.core.config import Settings
from app.risk.engine import RiskEngine
from app.risk.schemas import PortfolioSnapshot, TradeProposalInput


@pytest.fixture
def engine() -> RiskEngine:
    return RiskEngine(whitelist={"AAPL", "MSFT"})


def proposal(ticker: str = "AAPL", price: float = 10.0, qty: float = 1.0) -> TradeProposalInput:
    return TradeProposalInput(
        ticker=ticker,
        side="BUY",
        quantity=qty,
        price=price,
        confidence=0.9,
        submitted_at=datetime(2026, 1, 1, 15, 0, 0),
    )


def test_reject_order_over_100(engine: RiskEngine):
    decision = engine.validate(proposal(price=101.0, qty=1.0), PortfolioSnapshot(total_value=200, current_allocations={}))
    assert not decision.approved
    assert "Order exceeds max order value." in decision.rejection_reasons


def test_reject_non_whitelisted(engine: RiskEngine):
    decision = engine.validate(proposal(ticker="TSLA"), PortfolioSnapshot(total_value=200, current_allocations={}))
    assert not decision.approved
    assert "Ticker is not whitelisted." in decision.rejection_reasons


def test_reject_live_trading_mode():
    with pytest.raises(ValueError, match="Live trading is disabled"):
        s = Settings(ENABLE_LIVE_TRADING=True)
        s.validate_safety()
