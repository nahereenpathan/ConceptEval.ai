from functools import lru_cache

from app.analysis.orchestrator import ReviewOrchestrator
from app.core.config import Settings, get_settings


@lru_cache
def get_orchestrator() -> ReviewOrchestrator:
    settings: Settings = get_settings()
    return ReviewOrchestrator(settings)
