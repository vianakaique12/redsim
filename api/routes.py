from fastapi import APIRouter, Depends, Request

from api.dependencies import get_simulation_service, verify_token
from api.middleware import limiter
from domain.models import TaskRequest, TaskResponse
from services.simulation_service import SimulationService

router = APIRouter()


@router.get("/", tags=["Info"], summary="Project information")
@limiter.limit("120/minute")
async def root(request: Request) -> dict[str, str]:
    return {
        "project": "RedSim v2",
        "status": "running",
        "docs": "/docs",
    }


@router.get("/health", tags=["Health"], summary="Health check")
@limiter.limit("120/minute")
async def health(request: Request) -> dict[str, str]:
    return {"status": "ok"}


@router.post(
    "/simulate/task",
    response_model=TaskResponse,
    tags=["Simulation"],
    summary="Simulate a Purple Team task",
)
@limiter.limit("30/minute")
async def simulate_task(
    request: Request,
    task: TaskRequest,
    _: None = Depends(verify_token),
    service: SimulationService = Depends(get_simulation_service),
) -> TaskResponse:
    return await service.simulate_task(task)
