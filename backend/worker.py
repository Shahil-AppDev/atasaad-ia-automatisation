"""
Redis queue worker — runs independently from the FastAPI server.
Processes jobs enqueued via queue_service.enqueue_job().
"""
import asyncio
import importlib
import json
from app.core.redis import redis_client
from app.core.logging import configure_logging, logger

QUEUE_NAME = "tiktok_saas:jobs"


async def process_job(raw: str) -> None:
    job = json.loads(raw)
    job_id = job["id"]
    task_path = job["task"]
    payload = job["payload"]

    module_path, fn_name = task_path.rsplit(".", 1)
    module = importlib.import_module(module_path)
    fn = getattr(module, fn_name)

    logger.info("job_started", job_id=job_id, task=task_path)
    try:
        await fn(payload)
        logger.info("job_completed", job_id=job_id)
    except Exception as exc:
        logger.error("job_failed", job_id=job_id, error=str(exc))


async def main() -> None:
    configure_logging()
    logger.info("worker_started", queue=QUEUE_NAME)

    while True:
        _, raw = await redis_client.brpop(QUEUE_NAME, timeout=0)
        asyncio.create_task(process_job(raw))


if __name__ == "__main__":
    asyncio.run(main())
