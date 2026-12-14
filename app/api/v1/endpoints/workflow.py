from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependecies import get_current_user
from app.models.user import User
from app.schemas.workflow import (WorkflowCreate, WorkflowUpdate, WorkflowResponse)
from app.services.workflow_service import WorkflowService

router = APIRouter(
    prefix="/workflows",
    tags=["Workflows"],
)

@router.post(
    "/",
    response_model=WorkflowResponse,
    status_code=status.HTTP_201_CREATED,
)

def create_workflow(
    workflow_data: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return WorkflowService.create_workflow(
            db=db,
            user_id=current_user.id,
            workflow_data=workflow_data,
        )
        
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )
        
@router.get(
    "/workspace/{workspace_id}",
    response_model=list[WorkflowResponse]
) 
def list_workflow(
    workspace_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return WorkflowService.get_workflows(
            db=db,
            workspace_id=workspace_id,
            user_id=current_user.id,
        )
    
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )
        
@router.get(
    "/{workflow_id}",
)
def read_workflow(
    workflow_id:int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return WorkflowService.get_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=current_user.id,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )
        
@router.patch(
    "/{workflow_id}",
    response_model=WorkflowResponse,
)
def update_workflow(
    workflow_id: int,
    workflow_data: WorkflowUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        return WorkflowService.update_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=current_user,
            workflow_data=workflow_data,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )
    
@router.delete(
    "/{workflow_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_workflow(
    workflow_id:int,
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        WorkflowService.delete_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=current_user.id,
        )
    except ValueError as exc:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        )
    except PermissionError as exc:
        return HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )
        
    