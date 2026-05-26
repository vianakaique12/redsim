from fastapi import FastAPI

from api.middleware import register_middleware
from api.routes import router
from infrastructure.config import get_settings

settings = get_settings()

app = FastAPI(
    title="RedSim v2 - Async Threat Simulation Framework",
    description=(
        "Educational Purple Team API for secure task simulation, "
        "observability, and attack/defense workflow automation."
    ),
    version="2.0.0",
)

register_middleware(app, allowed_origins=settings.cors_origins)
app.include_router(router)
