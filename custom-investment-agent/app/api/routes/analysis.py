from pydantic import BaseModel
from fastapi import APIRouter

from app.ai.analyst import AnalystService
from app.ai.llm_client import RuleBasedLLMClient

router = APIRouter()


class AnalysisRequest(BaseModel):
    ticker: str
    user_question: str
    retrieved_context: list[str] = []
    recent_price_summary: str
    strategy_rules: str


@router.post("/run")
def run_analysis(req: AnalysisRequest) -> dict:
    service = AnalystService(client=RuleBasedLLMClient())
    result = service.run(
        ticker=req.ticker,
        user_question=req.user_question,
        retrieved_context=req.retrieved_context,
        recent_price_summary=req.recent_price_summary,
        strategy_rules=req.strategy_rules,
    )
    return result.model_dump()
