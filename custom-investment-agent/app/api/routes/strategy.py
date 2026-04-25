from fastapi import APIRouter

from app.strategy.rules import generate_proposal
from app.strategy.schemas import StrategyInput

router = APIRouter()


@router.post("/propose")
def propose(req: StrategyInput) -> dict:
    return generate_proposal(req).model_dump()
