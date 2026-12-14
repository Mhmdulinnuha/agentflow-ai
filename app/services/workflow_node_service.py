from sqlalchemy.orm import Session
from app.repositories.workflow_node_repository import(
    WorkflowNodeRepository
)
from app.services.workflow_service import WorkflowService
from app.schemas.workflow_node import (
    WorkflowNodeCreate,
    WorkflowNodeUpdate,
)

class WorkflowNodeService:
    @staticmethod
    def create_node(
        db:Session,
        user_id:int,
        node_data: WorkflowNodeCreate,
    ):
        WorkflowService.get_workflow(
            db=db,
            workflow_id=node_data.workflow_id,
            user_id=user_id,
        )
        
        data = node_data.model_dump()
        
        return WorkflowNodeRepository.create(
            db=db,
            node_data=data,
        )
    
    @staticmethod
    def get_nodes(
        db:Session,
        workflow_id:int,
        user_id:int,
    ):
        WorkflowService.get_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=user_id,
        )
        
        return WorkflowNodeRepository.get_by_workflow(
            db=db,
            workflow_id=workflow_id,
        )
        
    @staticmethod
    def update_node(
        db:Session,
        node_id:int,
        user_id:int,
        node_data:WorkflowNodeUpdate,
    ):
        node = WorkflowNodeRepository.get_by_id(
            db=db,
            node_id=node_id,
        )
        
        if not node:
            raise ValueError("Node Tidak Ditembukan")
        
        workflow = WorkflowService.get_workflow(
            db=db,
            workflow_id=node.workflow_id,
            user_id=user_id
        )
        
        membership = WorkflowService._get_membership(
            db=db,
            workspace_id=workflow.workspace_id,
            user_id=user_id,
        )
        
        if membership.role not in ["owner", "admin"]:
            raise PermissionError(
                "Hanya owner dan admin yang dapat mengubah node"
            ) 
        update_data = node_data.model_dump(
            exclude_unset=True,
        )
        
        return WorkflowNodeRepository.update(
            db=db,
            node=node,
            update_data=update_data,
        )
        
    @staticmethod
    def delete_node(
        db:Session,
        node_id:int,
        user_id:int,
    ):
        node = WorkflowNodeRepository.get_by_id(
            db=db,
            node_id=node_id,
        )
        
        if not node:
            raise ValueError("Node tidak ditemukan")
        
        workflow = WorkflowService.get_workflow(
            db=db,
            workflow_id=node.workflow_id,
            user_id=user_id,
        )
        
        membership = WorkflowService._get_membership(
            db=db,
            workspace_id=workflow.workspace_id,
            user_id=user_id,
        )
        
        if membership.role !="owner":
            raise PermissionError(
                "Hanya owner yang dapat menghapus node"
            )
        
        WorkflowNodeRepository.delete(
            db=db,
            node=node,
        )
        
        
