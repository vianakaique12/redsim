from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from infrastructure.config import get_settings
from services.simulation_service import SimulationService

bearer_scheme = HTTPBearer(auto_error=False)


def verify_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> None:
    settings = get_settings()
    if not settings.api_token:
        raise HTTPException(status_code=500, detail="Server auth not configured")

    if credentials is None or credentials.credentials != settings.api_token:
        raise HTTPException(status_code=401, detail="Unauthorized")


def get_simulation_service() -> SimulationService:
    return SimulationService()
