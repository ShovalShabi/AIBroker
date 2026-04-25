from datetime import datetime

from app.broker.base import BrokerClient
from app.risk.schemas import TradeProposalInput


class SimulatorBrokerClient(BrokerClient):
    def __init__(self):
        self.trades: list[dict] = []

    def place_paper_order(self, proposal: TradeProposalInput) -> dict:
        trade = {
            "ticker": proposal.ticker.upper(),
            "side": proposal.side,
            "quantity": proposal.quantity,
            "fill_price": proposal.price,
            "filled_at": datetime.utcnow().isoformat(),
        }
        self.trades.append(trade)
        return trade

    def place_live_order(self, proposal: TradeProposalInput) -> dict:
        raise NotImplementedError("Live trading is disabled by design.")
