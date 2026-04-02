from fastapi import APIRouter
from app.api.v1.endpoints import auth, videos, automations, accounts, webhooks

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(videos.router, prefix="/videos", tags=["videos"])
api_router.include_router(automations.router, prefix="/automations", tags=["automations"])
api_router.include_router(accounts.router, prefix="/accounts", tags=["accounts"])
api_router.include_router(webhooks.router, prefix="/webhooks", tags=["webhooks"])
