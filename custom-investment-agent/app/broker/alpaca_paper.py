from app.broker.base import BrokerClient
from app.risk.schemas import TradeProposalInput


class AlpacaPaperBrokerClient(BrokerClient):
    def __init__(self, api_key: str, secret_key: str, base_url: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.base_url = base_url

    def place_paper_order(self, proposal: TradeProposalInput) -> dict:
        return {
            "status": "not_implemented",
            "message": "Paper Alpaca integration skeleton only.",
            "ticker": proposal.ticker.upper(),
        }

    def place_live_order(self, proposal: TradeProposalInput) -> dict:
        raise NotImplementedError("Live trading is disabled by design.")
