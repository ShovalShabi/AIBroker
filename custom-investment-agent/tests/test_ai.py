from app.ai.analyst import AnalysisResult, AnalystService
from app.ai.llm_client import RuleBasedLLMClient


def test_analyst_schema_validates():
    service = AnalystService(client=RuleBasedLLMClient())
    result = service.run(
        ticker="AAPL",
        user_question="Is it oversold?",
        retrieved_context=["Context"],
        recent_price_summary="Down 5% week-over-week",
        strategy_rules="buy when RSI below threshold",
    )
    assert isinstance(result, AnalysisResult)
    assert 0 <= result.confidence <= 1
