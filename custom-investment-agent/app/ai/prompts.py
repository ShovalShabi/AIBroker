def build_analysis_prompt(
    ticker: str,
    user_question: str,
    retrieved_context: list[str],
    price_summary: str,
    strategy_rules: str,
) -> str:
    context = "\n".join(retrieved_context)
    return (
        f"Ticker: {ticker}\n"
        f"Question: {user_question}\n"
        f"Price Summary: {price_summary}\n"
        f"Strategy Rules: {strategy_rules}\n"
        f"Context:\n{context}\n"
        "Return JSON with summary, bullish_arguments, bearish_arguments, risks, suggested_action, confidence, explanation."
    )
