from abc import ABC, abstractmethod

from app.market_data.schemas import OHLCVBar


class MarketDataProvider(ABC):
    @abstractmethod
    def fetch_bars(self, ticker: str, period: str = "3mo", interval: str = "1d") -> list[OHLCVBar]:
        raise NotImplementedError
