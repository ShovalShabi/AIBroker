from sqlalchemy.orm import Session

from app.db.models import Asset, PriceBar
from app.market_data.providers.base import MarketDataProvider


class MarketDataService:
    def __init__(self, provider: MarketDataProvider):
        self.provider = provider

    def sync(self, db: Session, ticker: str, period: str = "3mo", interval: str = "1d") -> int:
        bars = self.provider.fetch_bars(ticker=ticker, period=period, interval=interval)
        asset = db.query(Asset).filter(Asset.ticker == ticker.upper()).first()
        if not asset:
            asset = Asset(ticker=ticker.upper(), name=ticker.upper())
            db.add(asset)
            db.flush()

        for bar in bars:
            db.add(
                PriceBar(
                    asset_id=asset.id,
                    date=bar.timestamp,
                    open=bar.open,
                    high=bar.high,
                    low=bar.low,
                    close=bar.close,
                    volume=bar.volume,
                )
            )
        db.commit()
        return len(bars)
