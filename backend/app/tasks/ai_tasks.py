import json
from app.services.ai_service import generate_script
from app.core.redis import redis_client
from app.core.logging import logger


async def generate_video_script(payload: dict) -> dict:
    video_id = payload["video_id"]
    niche = payload.get("niche", "general")
    tone = payload.get("tone", "engaging")
    duration = payload.get("duration", 60)

    logger.info("generating_script", video_id=video_id, niche_value=niche)

    try:
        script = await generate_script(niche, tone, duration)

        result = {"video_id": video_id, "script": script, "status": "completed"}
        await redis_client.setex(
            f"tiktok_saas:job_result:{video_id}",
            3600,
            json.dumps(result),
        )
        logger.info("script_generated", video_id=video_id)
        return result

    except Exception as exc:
        logger.error("script_generation_failed", video_id=video_id, error=str(exc))
        raise
