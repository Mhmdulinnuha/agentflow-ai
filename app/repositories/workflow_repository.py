from sqlalchemy.orm import Session
from app.models.workflow import Workflow

class WorkflowRepository:
    
    @staticmethod
    def create(
        db:Session,
        workflow_data:dict,
    )-> Workflow:
        """
        Membuat workflow baru di database.
        """
        
        workflow = Workflow(**workflow_data)
        
        db.add(workflow)
        db.commit()
        db.refresh(workflow)
        
    @staticmethod
    def get_by_id(
        db: Session,
        workflow_id:int,
    )-> Workflow | None :
        """
        Mengambil workflow berdasarkan ID.
        """
        
        return(
            db.query(Workflow)
            .filter(Workflow.id == workflow_id)
            .first()
        )
        
    @staticmethod
    def get_by_workspace(
        db: Session,
        workspace_id: int,
    )-> list[Workflow]:
        """
        Mengambil seluruh workflow dalam workspace.
        """
        return(
            db.query(Workflow)
            .filter(Workflow.workspace_id == workspace_id)
            .order_by(Workflow.created_at.desc())
            .all()
        )
        
    @staticmethod
    def update(
        db: Session,
        workflow: Workflow,
        update_data: dict,
    )-> Workflow:
        """
        Mengubah data workflow.
        """
        
        for key, value in update_data.items():
            setattr(workflow, key, value)
        db.commit
        db.refresh(workflow)
        
        return workflow
        
    @staticmethod
    def delete(
        db: Session,
        workflow: Workflow,
    )-> None:
        """
        Menghapus workflow dari database.
        """
        
        db.delete(workflow)
        db.commit
