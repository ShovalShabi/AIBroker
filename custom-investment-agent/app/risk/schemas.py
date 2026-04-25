from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class TradeProposalInput(BaseModel):
    ticker: str
    side: Literal["BUY", "SELL"]
    quantity: float = Field(gt=0)
    price: float = Field(gt=0)
    order_type: Literal["market"] = "market"
    confidence: float = Field(ge=0, le=1)
    ai_supported: bool = True
    instrument_type: Literal["equity", "option", "crypto", "forex"] = "equity"
    use_margin: bool = False
    is_short: bool = False
    submitted_at: datetime


class PortfolioSnapshot(BaseModel):
    total_value: float
    current_allocations: dict[str, float] = {}


class RiskDecisionOut(BaseModel):
    approved: bool
    queued: bool = False
    rejection_reasons: list[str] = []
