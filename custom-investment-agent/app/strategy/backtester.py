from app.strategy.rules import generate_proposal
from app.strategy.schemas import StrategyInput


def backtest(prices: list[float], ticker: str, watchlist: list[str]) -> list[str]:
    actions: list[str] = []
    for i in range(15, len(prices) + 1):
        proposal = generate_proposal(StrategyInput(ticker=ticker, prices=prices[:i], watchlist=watchlist))
        actions.append(proposal.action)
    return actions
