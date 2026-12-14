
from sqlalchemy.orm import Session

from app.models.workspace_member import WorkspaceMember
from app.repositories.workflow_repository import WorkflowRepository
from app.schemas.workflow import WorkflowCreate, WorkflowUpdate


class WorkflowService:

    @staticmethod
    def _get_membership(
        db: Session,
        workspace_id: int,
        user_id: int,
    ):
        """
        Memeriksa apakah user merupakan anggota workspace.
        """

        membership = (
            db.query(WorkspaceMember)
            .filter(
                WorkspaceMember.workspace_id == workspace_id,
                WorkspaceMember.user_id == user_id,
            )
            .first()
        )

        if not membership:
            raise PermissionError(
                "User tidak memiliki akses ke workspace ini"
            )

        return membership

    @staticmethod
    def create_workflow(
        db: Session,
        user_id: int,
        workflow_data: WorkflowCreate,
    ):
        """
        Membuat workflow baru.
        """

        WorkflowService._get_membership(
            db=db,
            workspace_id=workflow_data.workspace_id,
            user_id=user_id,
        )

        data = workflow_data.model_dump()

        data["created_by"] = user_id
        data["status"] = "draft"

        return WorkflowRepository.create(
            db=db,
            workflow_data=data,
        )

    @staticmethod
    def get_workflows(
        db: Session,
        workspace_id: int,
        user_id: int,
    ):
        """
        Mengambil daftar workflow dalam workspace.
        """

        WorkflowService._get_membership(
            db=db,
            workspace_id=workspace_id,
            user_id=user_id,
        )

        return WorkflowRepository.get_by_workspace(
            db=db,
            workspace_id=workspace_id,
        )

    @staticmethod
    def get_workflow(
        db: Session,
        workflow_id: int,
        user_id: int,
    ):
        """
        Mengambil detail workflow.
        """

        workflow = WorkflowRepository.get_by_id(
            db=db,
            workflow_id=workflow_id,
        )

        if not workflow:
            raise ValueError("Workflow tidak ditemukan")

        WorkflowService._get_membership(
            db=db,
            workspace_id=workflow.workspace_id,
            user_id=user_id,
        )

        return workflow

    @staticmethod
    def update_workflow(
        db: Session,
        workflow_id: int,
        user_id: int,
        workflow_data: WorkflowUpdate,
    ):
        """
        Mengubah workflow.
        """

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
                "Hanya owner atau admin yang dapat mengubah workflow"
            )

        update_data = workflow_data.model_dump(
            exclude_unset=True
        )

        return WorkflowRepository.update(
            db=db,
            workflow=workflow,
            update_data=update_data,
        )

    @staticmethod
    def delete_workflow(
        db: Session,
        workflow_id: int,
        user_id: int,
    ):
        """
        Menghapus workflow.
        """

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

        if membership.role != "owner":
            raise PermissionError(
                "Hanya owner yang dapat menghapus workflow"
            )

        WorkflowRepository.delete(
            db=db,
            workflow=workflow,
        )
