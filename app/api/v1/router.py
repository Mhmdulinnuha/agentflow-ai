from fastapi import APIRouter
from app.api.v1.endpoints import health, users, auth
from app.api.v1.endpoints import workspace
from app.api.v1.endpoints import workspace_member

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(users.router)
api_router.include_router(auth.router)
api_router.include_router(workspace.router)
api_router.include_router(workspace_member.router)