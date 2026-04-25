from app.strategy.indicators import rsi, sma
from app.strategy.schemas import StrategyInput, StrategyProposal


def generate_proposal(data: StrategyInput) -> StrategyProposal:
    ticker = data.ticker.upper()
    if ticker not in {t.upper() for t in data.watchlist}:
        return StrategyProposal(action="WATCH", reason="Ticker not in watchlist.")

    if len(data.prices) < 15:
        return StrategyProposal(action="WATCH", reason="Insufficient history.")

    current = data.prices[-1]
    entry = data.prices[0]
    current_rsi = rsi(data.prices)
    sma200 = sma(data.prices, 200)

    if entry > 0:
        loss = (entry - current) / entry
        if loss >= data.max_loss_pct or loss >= data.stop_loss_pct:
            return StrategyProposal(action="SELL", reason="Stop-loss or max-loss triggered.")

    below_sma200 = sma200 is not None and current < sma200
    if current_rsi is not None and current_rsi < 35 and (below_sma200 or not data.require_below_sma200_for_buy):
        return StrategyProposal(action="BUY", reason="RSI < 35 and buy condition satisfied.")

    return StrategyProposal(action="HOLD", reason="No deterministic trigger fired.")
