from fastapi import APIRouter

from app.market_data.providers.yfinance_provider import YFinanceProvider
from app.market_data.schemas import SyncRequest

router = APIRouter()


@router.post("/sync")
def sync_market_data(req: SyncRequest) -> dict:
    provider = YFinanceProvider()
    bars = provider.fetch_bars(req.ticker, req.period, req.interval)
    return {"ticker": req.ticker.upper(), "bars_fetched": len(bars)}
