import logging

from fastapi import APIRouter, Depends, HTTPException

from app.analysis.orchestrator import ReviewOrchestrationError, ReviewOrchestrator
from app.api.deps import get_orchestrator
from app.core.config import Settings, get_settings
from app.models.requests import ReviewRequest
from app.models.responses import ReviewReport

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["review"])


@router.post("/review", response_model=ReviewReport)
async def review_code(
    request: ReviewRequest,
    orchestrator: ReviewOrchestrator = Depends(get_orchestrator),
    settings: Settings = Depends(get_settings),
) -> ReviewReport:
    if len(request.source_code) > settings.max_source_code_chars:
        raise HTTPException(
            status_code=413,
            detail=f"source_code exceeds the {settings.max_source_code_chars} character limit",
        )

    try:
        return await orchestrator.run_review(request)
    except ReviewOrchestrationError as exc:
        logger.exception("Review pipeline failed")
        raise HTTPException(status_code=502, detail=str(exc)) from exc
