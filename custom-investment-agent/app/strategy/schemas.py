from typing import Literal

from pydantic import BaseModel


class StrategyInput(BaseModel):
    ticker: str
    prices: list[float]
    watchlist: list[str]
    stop_loss_pct: float = 0.08
    max_loss_pct: float = 0.15
    require_below_sma200_for_buy: bool = True


class StrategyProposal(BaseModel):
    action: Literal["BUY", "SELL", "HOLD", "WATCH"]
    reason: str
