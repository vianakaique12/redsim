from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

SUPPORTED_TASK_TYPES = {
    "recon",
    "initial-access-sim",
    "lateral-movement-sim",
    "resource-development",
    "phishing-sim",
}


class TaskRequest(BaseModel):
    type: str = Field(
        min_length=1,
        max_length=128,
        description=(
            "Task type to simulate. Supported: recon, initial-access-sim, "
            "lateral-movement-sim, resource-development, phishing-sim."
        ),
    )
    payload: dict[str, Any] = Field(
        default_factory=dict,
        description="Task parameters used by the simulation workflow.",
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="Creation time in UTC.",
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "type": "recon",
                "payload": {"target": "example.com", "technique": "dns-enum"},
                "created_at": "2026-05-25T14:00:00Z",
            }
        }
    )


class TaskResponse(BaseModel):
    status: str = Field(description="Task execution result.")
    task_type: str = Field(description="The simulated task type.")
    technique_id: str = Field(description="MITRE ATT&CK technique ID.")
    technique_name: str = Field(description="MITRE ATT&CK technique name.")
    processed_at: datetime = Field(description="Processing time in UTC.")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "simulated",
                "task_type": "recon",
                "technique_id": "T1595",
                "technique_name": "Active Scanning",
                "processed_at": "2026-05-25T14:00:01Z",
            }
        }
    )
