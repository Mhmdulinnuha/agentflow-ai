
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependecies import get_current_user
from app.models.user import User

from app.schemas.workflow_edge import (
    WorkflowEdgeCreate,
    WorkflowEdgeResponse,
)

from app.services.workflow_edge_service import (
    WorkflowEdgeService,
)


router = APIRouter(
    prefix="/workflows/{workflow_id}/edges",
    tags=["Workflow Edges"],
)


@router.post(
    "/",
    response_model=WorkflowEdgeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_edge(
    workflow_id: int,
    edge_data: WorkflowEdgeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if edge_data.workflow_id != workflow_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Workflow ID pada body tidak sesuai URL",
        )

    try:
        return WorkflowEdgeService.create_edge(
            db=db,
            user_id=current_user.id,
            edge_data=edge_data,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )


@router.get(
    "/",
    response_model=list[WorkflowEdgeResponse],
)
def list_edges(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return WorkflowEdgeService.get_edges(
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


@router.delete(
    "/{edge_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_edge(
    workflow_id: int,
    edge_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        WorkflowEdgeService.delete_edge(
            db=db,
            edge_id=edge_id,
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
