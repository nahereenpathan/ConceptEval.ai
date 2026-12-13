from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.review import router as review_router
from app.core.config import get_settings
from app.core.logging import configure_logging

configure_logging()
settings = get_settings()

app = FastAPI(
    title="Intent-Aware Code Review System",
    description="Reviews source code against a stated problem statement's functional goals and constraints.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(review_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
