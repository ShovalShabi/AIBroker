# Custom Investment Agent (Educational MVP)

## Purpose
This project is a backend-first educational system for learning AI agents, RAG, backtesting, and paper trading. It is **not financial advice** and **does not execute real-money trades**.

## Architecture
- **FastAPI** backend with modular domains (`market_data`, `rag`, `ai`, `strategy`, `risk`, `broker`, `audit`).
- **PostgreSQL + SQLAlchemy** models for assets, price bars, analysis runs, proposals, risk decisions, and audit logs.
- **Qdrant-ready RAG pipeline** with local chunking + embedding abstraction.
- **Deterministic risk engine** gates all paper-trading proposals.
- **Simulator broker** for execution in simulation mode only.

## Safety model
- Live trading is disabled by default with `ENABLE_LIVE_TRADING=false`.
- If enabled, startup/config validation raises immediately.
- LLM analysis only produces structured research output; it cannot directly place orders.
- Risk validation is deterministic and required before simulated execution.
- All key events can be recorded in audit logs.

## Setup instructions
1. Ensure Python 3.12 is installed.
2. Copy environment variables:
   ```bash
   cp .env.example .env
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run API locally:
   ```bash
   uvicorn app.main:app --reload
   ```

## Docker Compose
```bash
docker compose up --build
```
Starts API, PostgreSQL, and Qdrant.

## Run tests
```bash
pytest
```

## Why real-money trading is disabled
This repository is intentionally educational and safety-first. Live trading paths are blocked with explicit exceptions to prevent accidental brokerage activity.

## Future roadmap
- Alembic migrations and production-grade DB initialization.
- Real OpenAI embedding/chat client integration behind strict abstraction interfaces.
- Full Qdrant client integration and metadata filtering.
- Expanded backtesting framework and metrics.
- Better audit persistence and traceability across every API action.
