from fastapi import APIRouter, Request, HTTPException, Header
from app.core.config import settings
from app.core.logging import logger
from app.services.queue_service import enqueue_job

router = APIRouter()


@router.post("/n8n")
async def n8n_webhook(
    request: Request,
    x_webhook_secret: str = Header(default=None),
):
    if x_webhook_secret != settings.N8N_WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Unauthorized")

    payload = await request.json()
    event_type = payload.get("event")

    logger.info("n8n_webhook_received", event_type=event_type)

    handlers = {
        "video.generate": "tasks.ai_tasks.generate_video_script",
        "video.publish": "tasks.publish_tasks.publish_video",
        "analytics.sync": "tasks.analytics_tasks.sync_analytics",
    }

    task_path = handlers.get(event_type)
    if not task_path:
        return {"status": "ignored", "event": event_type}

    job_id = await enqueue_job(task_path, payload)
    return {"status": "queued", "job_id": job_id, "event": event_type}
