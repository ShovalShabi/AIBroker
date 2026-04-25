from abc import ABC, abstractmethod

from app.risk.schemas import TradeProposalInput


class BrokerClient(ABC):
    @abstractmethod
    def place_paper_order(self, proposal: TradeProposalInput) -> dict:
        raise NotImplementedError

    @abstractmethod
    def place_live_order(self, proposal: TradeProposalInput) -> dict:
        raise NotImplementedError
