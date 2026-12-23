import logging
from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings

logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

app = FastAPI(
    title="Team Service API",
    version="1.0.0",
    description="A modular feedback data service with aggregate analytics.",
)
app.include_router(router)

@app.get("/health", tags=["operations"])
def health():
    return {"status": "ok", "environment": settings.app_env}
