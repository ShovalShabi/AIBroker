from datetime import datetime

from pydantic import BaseModel


class OHLCVBar(BaseModel):
    ticker: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float


class SyncRequest(BaseModel):
    ticker: str
    period: str = "3mo"
    interval: str = "1d"
