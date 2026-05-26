import asyncio
import random
from datetime import datetime, timezone

from infrastructure.logging import get_logger

logger = get_logger("AgentSimulator")


async def beacon(agent_id: str) -> None:
    base_sleep = 5
    jitter = 3

    while True:
        delay = base_sleep + random.uniform(0, jitter)
        logger.info(f"{agent_id} beacon at {datetime.now(timezone.utc).isoformat()}")
        await asyncio.sleep(delay)
