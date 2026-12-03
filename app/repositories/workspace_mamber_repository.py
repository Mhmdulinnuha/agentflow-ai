from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.workspace_member import WorkspaceMember


def create_member(
    db: Session,
    member: WorkspaceMember,
)-> WorkspaceMember:
    """
    Menambahkan anggota baru ke workspace.
    """
    
    db.add(member)
    db.flush()
    
    return member

def get_member(
    db: Session,
    workspace_id: int,
    user_id: int,
) -> WorkspaceMember | None:
    """
    Memeriksa apakah user merupakan anggota workspace.
    """
    
    statement = select(WorkspaceMember).where(
        WorkspaceMember.workspace_id == workspace_id,
        WorkspaceMember.user_id == user_id,
    )
    
    return db.scalar(statement)

def get_workspace_members(
    db: Session,
    workspace_id: int,
) -> list[WorkspaceMember]:
    """
    Mengambil seluruh anggota workspace.
    """
    
    statement = (
        select(WorkspaceMember)
        .where(WorkspaceMember.workspace_id == workspace_id)
        .order_by(WorkspaceMember.joined_at.asc())
    )
    
    return list(db.scalars(statement).all())

def update_member_role(
    db: Session,
    member: WorkspaceMember,
    role: str,
) -> WorkspaceMember:
    """
    Mengubah role anggota workspace.
    """
    
    member.role = role
    db.flush()
    return member

def delete_member(
    db: Session,
    member: WorkspaceMember,
) -> None:
    """
    Menghapus anggota dari workspace.
    """
    
    db.delete(member)
    db.flush()