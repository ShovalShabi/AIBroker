from datetime import datetime

from app.broker.simulator import SimulatorBrokerClient
from app.risk.schemas import TradeProposalInput


def test_simulator_records_trade():
    broker = SimulatorBrokerClient()
    trade = broker.place_paper_order(
        TradeProposalInput(
            ticker="AAPL",
            side="BUY",
            quantity=1,
            price=10,
            confidence=0.9,
            submitted_at=datetime(2026, 1, 1, 15, 0, 0),
        )
    )
    assert trade["ticker"] == "AAPL"
    assert len(broker.trades) == 1
