from fastapi import FastAPI

from app.api.routes import analysis, audit, health, market_data, paper_trading, rag, strategy

app = FastAPI(title="Custom Investment Agent", version="0.1.0")

app.include_router(health.router)
app.include_router(market_data.router, prefix="/market-data", tags=["market-data"])
app.include_router(rag.router, prefix="/rag", tags=["rag"])
app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
app.include_router(strategy.router, prefix="/strategy", tags=["strategy"])
app.include_router(paper_trading.router, prefix="/paper-trading", tags=["paper-trading"])

app.include_router(audit.router)
