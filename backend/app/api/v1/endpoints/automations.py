import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from app.db.session import get_db
from app.models.automation import Automation, AutomationStatus, TriggerType
from app.api.deps import get_current_user
from app.models.user import User
from app.services.n8n_service import trigger_n8n_workflow

router = APIRouter()


class AutomationCreateRequest(BaseModel):
    name: str
    n8n_workflow_id: str
    trigger_type: TriggerType = TriggerType.manual


@router.get("/")
async def list_automations(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(Automation).where(Automation.user_id == current_user.id))
    return result.scalars().all()


@router.post("/", status_code=201)
async def create_automation(
    payload: AutomationCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    automation = Automation(
        id=str(uuid.uuid4()),
        user_id=current_user.id,
        name=payload.name,
        n8n_workflow_id=payload.n8n_workflow_id,
        trigger_type=payload.trigger_type,
    )
    db.add(automation)
    await db.commit()
    await db.refresh(automation)
    return automation


@router.post("/{automation_id}/trigger")
async def trigger_automation(
    automation_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Automation).where(Automation.id == automation_id, Automation.user_id == current_user.id)
    )
    automation = result.scalar_one_or_none()
    if not automation:
        raise HTTPException(status_code=404, detail="Automation not found")

    response = await trigger_n8n_workflow(automation.n8n_workflow_id, {"automation_id": automation_id})
    return {"status": "triggered", "n8n_response": response}
