# AGENTS.md

## Coding standards
- Use Python 3.12 type hints throughout the codebase.
- Keep modules small, readable, and domain-focused.
- Prefer deterministic logic in strategy and risk paths.
- Never put `try/catch` around imports unless explicitly required for optional integrations.

## Testing commands
- Run all tests: `pytest`
- Run a focused file: `pytest tests/test_risk_engine.py`

## Safety rules
- This project is educational software and not financial advice.
- Do not add any real-money execution capability.
- Only paper trading and simulation are allowed.
- LLM outputs must not directly execute broker actions.
- Risk checks must be deterministic and run before any simulated execution.

## Do not add live trading
- `ENABLE_LIVE_TRADING` must remain disabled by default.
- Any future live-trading implementation must stay behind a disabled feature flag and explicit approvals.

## Risk/execution change policy
- Always add or update tests for any change affecting risk validation or order execution flow.
