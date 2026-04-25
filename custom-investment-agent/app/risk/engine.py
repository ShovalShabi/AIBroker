from datetime import time

from app.risk.schemas import PortfolioSnapshot, RiskDecisionOut, TradeProposalInput


class RiskEngine:
    def __init__(
        self,
        whitelist: set[str],
        min_price: float = 5.0,
        max_portfolio_value: float = 500.0,
        max_order_value: float = 100.0,
        max_allocation_per_ticker: float = 0.25,
    ):
        self.whitelist = {t.upper() for t in whitelist}
        self.min_price = min_price
        self.max_portfolio_value = max_portfolio_value
        self.max_order_value = max_order_value
        self.max_allocation_per_ticker = max_allocation_per_ticker

    def validate(self, proposal: TradeProposalInput, portfolio: PortfolioSnapshot) -> RiskDecisionOut:
        reasons: list[str] = []
        queued = False
        ticker = proposal.ticker.upper()
        order_value = proposal.quantity * proposal.price

        if portfolio.total_value > self.max_portfolio_value:
            reasons.append("Portfolio exceeds max allowed value.")
        if order_value > self.max_order_value:
            reasons.append("Order exceeds max order value.")
        if ticker not in self.whitelist:
            reasons.append("Ticker is not whitelisted.")
        if proposal.price < self.min_price:
            reasons.append("Penny stocks are not allowed.")
        if proposal.instrument_type != "equity":
            reasons.append("Only equities are allowed.")
        if proposal.use_margin:
            reasons.append("Margin is not allowed.")
        if proposal.is_short:
            reasons.append("Short selling is not allowed.")
        if proposal.ai_supported and proposal.confidence < 0.7:
            reasons.append("AI confidence below threshold.")

        projected = portfolio.current_allocations.get(ticker, 0.0) + order_value
        if projected > self.max_portfolio_value * self.max_allocation_per_ticker:
            reasons.append("Allocation per ticker exceeded.")

        market_open = time(13, 30) <= proposal.submitted_at.time() <= time(20, 0)
        if not market_open:
            queued = True

        return RiskDecisionOut(approved=len(reasons) == 0, queued=queued and len(reasons) == 0, rejection_reasons=reasons)
