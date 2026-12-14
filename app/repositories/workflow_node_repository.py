from sqlalchemy.orm import Session
from app.models.workflow_node import WorkflowNode

class WorkflowNodeRepository:
    
    @staticmethod
    def create(db:Session, node_data:dict)->WorkflowNode:
        node = WorkflowNode(**node_data)
        
        db.add(node)
        db.commit()
        db.refresh(node)
        
        return node
    
    @staticmethod
    def get_by_id(
        db:Session,
        node_id:int,
    ) -> WorkflowNode | None:
        return (
            db.query(WorkflowNode)
            .filter(WorkflowNode.id == node_id)
            .first()
        )
        
    @staticmethod
    def get_by_workflow(
        db:Session,
        workflow_id:int,
    ) -> list[WorkflowNode]:
        return(
            db.query(WorkflowNode)
            .filter(WorkflowNode.workflow_id == workflow_id)
            .all()
        )
        
    @staticmethod
    def update(
        db:Session,
        node: WorkflowNode,
        update_data: dict,
    ) -> WorkflowNode:
        for key, value in update_data.items():
            setattr(node, key, value)
        
        db.commit()
        db.refresh(node)
        
        return node
    
    @staticmethod
    def delete(
        db:Session,
        node:WorkflowNode,
    ) -> None:
        
        db.delete(node)
        db.commit
    