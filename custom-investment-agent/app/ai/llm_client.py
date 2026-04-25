from abc import ABC, abstractmethod


class LLMClient(ABC):
    @abstractmethod
    def complete_json(self, prompt: str) -> dict:
        raise NotImplementedError


class RuleBasedLLMClient(LLMClient):
    def complete_json(self, prompt: str) -> dict:
        sentiment = "WATCH"
        if "oversold" in prompt.lower():
            sentiment = "BUY"
        return {
            "summary": "Deterministic educational analysis.",
            "bullish_arguments": ["Potential mean reversion."],
            "bearish_arguments": ["Macro uncertainty."],
            "risks": ["High volatility", "Model uncertainty"],
            "suggested_action": sentiment,
            "confidence": 0.72,
            "explanation": "Generated via a deterministic local fallback client.",
        }
