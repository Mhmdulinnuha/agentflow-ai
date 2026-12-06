from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependecies import get_current_user
from app.models.user import User
from app.schemas.workspace import(
    WorkspaceCreate,
    WorkspaceUpdate,
    WorkspaceResponse,
)
from app.services import workspace_service

router = APIRouter(
    prefix="/workspace",
    tags=["Workspace"],
)

@router.post("/", response_model=WorkspaceResponse)
def createworkspace(
    workspace_data: WorkspaceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return workspace_service.create_workspace(
        db=db,
        user_id=current_user.id,
        workspace_data=workspace_data,
    )

@router.get("/", response_model=list[WorkspaceResponse])
def list_workspace(
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return workspace_service.get_user_workspace(
        db=db,
        user_id=current_user.id,
    )
    
@router.get("/{workspace_id}", response_model=WorkspaceResponse)
def read_workspace(
    workspace_id:int,
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return workspace_service.get_workspace(
            db=db,
            workspace_id=workspace_id,
            user_id=current_user.id,
        )
        
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )
        
@router.patch("/{workspace_id}", response_model=WorkspaceResponse)
def update_workspace(
    workspace_id:int,
    workspace_data: WorkspaceUpdate,
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return workspace_service.update_workspace(
            db=db,
            workspace_id=workspace_id,
            user_id=current_user.id,
            workspace_data=workspace_data,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="workspace not found"
        )
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )
    
@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workspace(
    workspace_id:int,
    db:Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        workspace_service.delete_workspace(
            db=db,
            workspace_id=workspace_id,
            user_id=current_user.id,
        )
    except ValueError as exc:
        raise ValueError(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="workspace not found"
        )
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        )