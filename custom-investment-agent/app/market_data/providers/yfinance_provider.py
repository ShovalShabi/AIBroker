from app.market_data.providers.base import MarketDataProvider
from app.market_data.schemas import OHLCVBar


class YFinanceProvider(MarketDataProvider):
    def fetch_bars(self, ticker: str, period: str = "3mo", interval: str = "1d") -> list[OHLCVBar]:
        try:
            import yfinance as yf
        except ImportError as exc:
            raise RuntimeError("yfinance is required for YFinanceProvider") from exc

        data = yf.Ticker(ticker).history(period=period, interval=interval)
        bars: list[OHLCVBar] = []
        for idx, row in data.iterrows():
            bars.append(
                OHLCVBar(
                    ticker=ticker.upper(),
                    timestamp=idx.to_pydatetime(),
                    open=float(row["Open"]),
                    high=float(row["High"]),
                    low=float(row["Low"]),
                    close=float(row["Close"]),
                    volume=float(row["Volume"]),
                )
            )
        return bars
