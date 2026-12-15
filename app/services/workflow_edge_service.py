from sqlalchemy.orm import Session
from app.models.workflow_node import WorkflowNode
from app.repositories.workflow_edge_repository import (
    WorkflowEdgeRepository
)
from app.services.workflow_service import WorkflowService
from app.schemas.workflow_edge import WorkflowEdgeCreate

class WorkflowEdgeService:
    
    @staticmethod
    def create_edge(
        db: Session,
        user_id: int,
        edge_data:WorkflowEdgeCreate,
    ):
        # Memastikan user memiliki akses ke workflow
        workflow = WorkflowService.get_workflow(
            db=db,
            workflow_id=edge_data.workflow_id,
            user_id=user_id
        )
        
        membership = WorkflowService._get_membership(
            db=db,
            workspace_id=workflow.workspace_id,
            user_id=user_id
        )
        
        if membership.role not in ["owner", "admin"]:
            raise PermissionError(
                "Hanya owner atau admin yang dapat membuat koneksi"
            ) 
            
        # Mengambil node asal dan tujuan
        source_node = (
            db.query(WorkflowNode)
            .filter(
                WorkflowNode.id == edge_data.source_node,
                WorkflowNode.workflow_id == edge_data.workflow_id,
            )
            .first
        )
        
        target_node = (
            db.query(WorkflowNode)
            .filter(
                WorkflowNode.id == edge_data.target_node_id,
                WorkflowNode.workflow_id == edge_data.workflow_id,
            )
            .first()
        )

        if not source_node or not target_node:
            raise ValueError(
                "Node asal atau tujuan tidak ditemukan dalam workflow"
            )

        if source_node.id == target_node.id:
            raise ValueError(
                "Node tidak boleh terhubung ke dirinya sendiri"
            )

        data = edge_data.model_dump()

        return WorkflowEdgeRepository.create(
            db=db,
            edge_data=data,
        )

    @staticmethod
    def get_edges(
        db: Session,
        workflow_id: int,
        user_id: int,
    ):
        WorkflowService.get_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=user_id,
        )

        return WorkflowEdgeRepository.get_by_workflow(
            db=db,
            workflow_id=workflow_id,
        )

    @staticmethod
    def delete_edge(
        db: Session,
        edge_id: int,
        workflow_id: int,
        user_id: int,
    ):
        edge = WorkflowEdgeRepository.get_by_id(
            db=db,
            edge_id=edge_id,
        )

        if not edge or edge.workflow_id != workflow_id:
            raise ValueError(
                "Edge tidak ditemukan dalam workflow ini"
            )

        workflow = WorkflowService.get_workflow(
            db=db,
            workflow_id=workflow_id,
            user_id=user_id,
        )

        membership = WorkflowService._get_membership(
            db=db,
            workspace_id=workflow.workspace_id,
            user_id=user_id,
        )

        if membership.role not in ["owner", "admin"]:
            raise PermissionError(
                "Hanya owner atau admin yang dapat menghapus koneksi"
            )

        WorkflowEdgeRepository.delete(
            db=db,
            edge=edge,
        )

        
