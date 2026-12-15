from fastapi import APIRouter
from app.api.v1.endpoints import health, users, auth
from app.api.v1.endpoints import workspace
from app.api.v1.endpoints import workspace_member
from app.api.v1.endpoints import workflow
from app.api.v1.endpoints import workflow_nodes
from app.api.v1.endpoints import workflow_edge

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(users.router)
api_router.include_router(auth.router)
api_router.include_router(workspace.router)
api_router.include_router(workspace_member.router)
api_router.include_router(workflow.router)
api_router.include_router(workflow_nodes.router)
api_router.include_router(workflow_edge.router)