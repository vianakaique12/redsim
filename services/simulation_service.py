from datetime import datetime, timezone

from fastapi import HTTPException

from domain.models import SUPPORTED_TASK_TYPES, TaskRequest, TaskResponse
from infrastructure.logging import get_logger

logger = get_logger("SimulationService")

_ATTACK_MAP: dict[str, tuple[str, str]] = {
    "recon": ("T1595", "Active Scanning"),
    "initial-access-sim": ("T1078", "Valid Accounts"),
    "lateral-movement-sim": ("T1021", "Remote Services"),
    "resource-development": ("T1583", "Acquire Infrastructure"),
    "phishing-sim": ("T1566", "Phishing"),
}


class SimulationService:
    async def simulate_task(self, task: TaskRequest) -> TaskResponse:
        if task.type not in SUPPORTED_TASK_TYPES:
            raise HTTPException(
                status_code=422,
                detail=(
                    f"Unknown task type '{task.type}'. "
                    f"Supported types: {sorted(SUPPORTED_TASK_TYPES)}"
                ),
            )

        technique_id, technique_name = _ATTACK_MAP[task.type]

        logger.info(
            f"Simulating task type={task.type} technique={technique_id}"
        )

        return TaskResponse(
            status="simulated",
            task_type=task.type,
            technique_id=technique_id,
            technique_name=technique_name,
            processed_at=datetime.now(timezone.utc),
        )
