
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependecies import get_current_user
from app.models.user import User

from app.schemas.workflow_node import (
    WorkflowNodeCreate,
    WorkflowNodeUpdate,
    WorkflowNodeResponse,
)

from app.services.workflow_node_service import (
    WorkflowNodeService,
)


router = APIRouter(
    prefix="/workflows/{workflow_id}/nodes",
    tags=["Workflow Nodes"],
)


@router.post(
    "/",
    response_model=WorkflowNodeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_node(
    workflow_id: int,
    node_data: WorkflowNodeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if node_data.workflow_id != workflow_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workflow ID pada body tidak sesuai URL",
        )

    try:
        return WorkflowNodeService.create_node(
            db=db,
            user_id=current_user.id,
            node_data=node_data,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )


@router.get(
    "/",
    response_model=list[WorkflowNodeResponse],
)
def list_nodes(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return WorkflowNodeService.get_nodes(
            db=db,
            workflow_id=workflow_id,
            user_id=current_user.id,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )


@router.patch(
    "/{node_id}",
    response_model=WorkflowNodeResponse,
)
def update_node(
    workflow_id: int,
    node_id: int,
    node_data: WorkflowNodeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        node = WorkflowNodeService.update_node(
            db=db,
            node_id=node_id,
            user_id=current_user.id,
            node_data=node_data,
        )

        if node.workflow_id != workflow_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Node tidak ditemukan dalam workflow ini",
            )

        return node

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )


@router.delete(
    "/{node_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_node(
    workflow_id: int,
    node_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        node = WorkflowNodeService.get_nodes(
            db=db,
            workflow_id=workflow_id,
            user_id=current_user.id,
        )

        if not any(item.id == node_id for item in node):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Node tidak ditemukan dalam workflow ini",
            )

        WorkflowNodeService.delete_node(
            db=db,
            node_id=node_id,
            user_id=current_user.id,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )
