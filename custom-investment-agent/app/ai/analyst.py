from typing import Literal

from pydantic import BaseModel, Field

from app.ai.llm_client import LLMClient
from app.ai.prompts import build_analysis_prompt


class AnalysisResult(BaseModel):
    summary: str
    bullish_arguments: list[str]
    bearish_arguments: list[str]
    risks: list[str]
    suggested_action: Literal["BUY", "HOLD", "SELL", "WATCH"]
    confidence: float = Field(ge=0.0, le=1.0)
    explanation: str


class AnalystService:
    def __init__(self, client: LLMClient):
        self.client = client

    def run(
        self,
        ticker: str,
        user_question: str,
        retrieved_context: list[str],
        recent_price_summary: str,
        strategy_rules: str,
    ) -> AnalysisResult:
        prompt = build_analysis_prompt(
            ticker=ticker,
            user_question=user_question,
            retrieved_context=retrieved_context,
            price_summary=recent_price_summary,
            strategy_rules=strategy_rules,
        )
        raw = self.client.complete_json(prompt)
        return AnalysisResult.model_validate(raw)
