import httpx
from app.core.config import settings
from app.core.logging import logger


async def trigger_n8n_workflow(workflow_id: str, payload: dict) -> dict:
    url = f"{settings.N8N_WEBHOOK_BASE_URL}/{workflow_id}"
    headers = {"x-webhook-secret": settings.N8N_WEBHOOK_SECRET}

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as exc:
            logger.error("n8n_trigger_failed", workflow_id=workflow_id, error=str(exc))
            raise
