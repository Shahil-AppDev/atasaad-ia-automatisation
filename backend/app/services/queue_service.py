import json
import uuid
from app.core.redis import redis_client

QUEUE_NAME = "tiktok_saas:jobs"


async def enqueue_job(task_path: str, payload: dict) -> str:
    job_id = str(uuid.uuid4())
    job = {"id": job_id, "task": task_path, "payload": payload}
    await redis_client.lpush(QUEUE_NAME, json.dumps(job))
    return job_id


async def get_job_status(job_id: str) -> dict | None:
    raw = await redis_client.get(f"tiktok_saas:job_result:{job_id}")
    if not raw:
        return None
    return json.loads(raw)
