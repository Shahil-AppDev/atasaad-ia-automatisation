import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import Optional

from app.db.session import get_db
from app.models.video import Video, VideoStatus
from app.api.deps import get_current_user
from app.models.user import User
from app.services.queue_service import enqueue_job

router = APIRouter()


class VideoCreateRequest(BaseModel):
    title: str
    niche: str
    tone: Optional[str] = "engaging"
    duration_seconds: Optional[int] = 60


class VideoResponse(BaseModel):
    id: str
    title: str
    status: str
    created_at: str

    model_config = {"from_attributes": True}


@router.get("/", response_model=list[VideoResponse])
async def list_videos(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Video).where(Video.user_id == current_user.id).order_by(Video.created_at.desc()).limit(50)
    )
    return result.scalars().all()


@router.post("/generate", status_code=status.HTTP_202_ACCEPTED)
async def generate_video(
    payload: VideoCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    video = Video(
        id=str(uuid.uuid4()),
        user_id=current_user.id,
        title=payload.title,
        script="",
        status=VideoStatus.processing,
    )
    db.add(video)
    await db.commit()

    await enqueue_job(
        "tasks.ai_tasks.generate_video_script",
        {"video_id": video.id, "niche": payload.niche, "tone": payload.tone, "duration": payload.duration_seconds},
    )

    return {"video_id": video.id, "status": "queued"}


@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(
    video_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Video).where(Video.id == video_id, Video.user_id == current_user.id))
    video = result.scalar_one_or_none()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    await db.delete(video)
