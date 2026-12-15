from sqlalchemy.orm import Session
from app.models.worflow_edge import WorkflowEdge

class WorkflowEdgeRepository:
    
    @staticmethod
    def create(
        db: Session,
        edge_data:dict,
    ) -> WorkflowEdge:
        edge = WorkflowEdge(**edge_data)
        
        db.add(edge)
        db.commit()
        db.refresh(edge)
        
        return edge
    
    @staticmethod
    def get_by_id(
        db: Session,
        edge_id:int,
    ) -> WorkflowEdge | None:
        return(
            db.query(WorkflowEdge)
            .filter(WorkflowEdge.id == edge_id)
            .first()
        )
    
    @staticmethod
    def get_by_workflow(
        db:Session,
        workflow_id:int,
    ) -> list[WorkflowEdge]:
        return(
            db.query(WorkflowEdge.workflow_id == workflow_id )
            .all
        )
    
    @staticmethod
    def delete(
        db:Session,
        edge:WorkflowEdge,
    ) -> None:
        db.delete(edge)
        db.commit()