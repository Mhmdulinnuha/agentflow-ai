from sqlalchemy.orm import Session
from app.models.workspace_member import WorkspaceMember
from app.repositories import workspace_mamber_repository
from app.services import authorization_service
from app.schemas.workspace_member import WorkspaceMemberCreate

def add_member_to_workspace(
    db: Session,
    workspace_id: int,
    requester_id: int,
    member_data: WorkspaceMemberCreate,
) -> WorkspaceMember:
    
    try:
        #Hanya owner dan admin yang boleh menambahkan anggota
        authorization_service.require_admin(
            db,
            workspace_id,
            requester_id,
        )
        
        # Pastikan user belum menjadi anggota
        existing_member = workspace_mamber_repository.get_member(
            db,
            workspace_id,
            requester_id,
        )
        
        if existing_member:
            raise ValueError(
                "User sudah menjadi anggota workspace"
            )
            
        # Membuat anggota baru
        member = WorkspaceMember(
            workspace_id=workspace_id,
            user_id=member_data.user_id,
            role=member_data.role,
        )
        
        workspace_mamber_repository.create_member(
            db,
            member,
        )
        
        db.commit()
        db.refresh(member)
        
        return member
    
    except Exception:
        db.rollback()
        raise
    
def get_workspace_members(
    db:Session,
    workspace_id:int,
    requester_id:int,
) -> list[WorkspaceMember]:
    
    # Pastikan requester merupakan anggota
    authorization_service.require_member(
        db,
        workspace_id,
        requester_id,
    )
    
    return workspace_mamber_repository.get_workspace_members(
        db,
        workspace_id,
    )
    
def change_member_role(
    db:Session,
    workspace_id:int,
    requester_id:int,
    target_user_id:int,
    new_role:str,
) -> WorkspaceMember:
    
    try:
        # Hanya owner yang boleh mengubah role
        authorization_service.require_owner(
            db,
            workspace_id,
            requester_id,
        )
        
        target_member = workspace_mamber_repository.get_member(
            db,
            workspace_id,
            target_user_id,
        )
        
        if not target_member:
            raise ValueError(
                "Anggota tidak ditemukan"
            )
        if target_member.role == "owner":
            raise ValueError(
                "Role owner tidak boleh diubah melalui operasi ini"
            )
        if new_role not in ["admin", "member"]:
            raise ValueError(
                "Role baru tidak valid"
            )
        
        workspace_mamber_repository.update_member_role(
            db,
            target_member,
            new_role,
        )
        
        db.commit()
        db.refresh(target_member)
        
        return target_member
    except Exception:
        db.rollback()
        raise
    
def remove_member_from_workspace(
    db:Session,
    workspace_id:int,
    requester_id:int,
    target_user_id:int,
) -> None:
    
    try:
        # Hanya owner dan admin yang boleh menghapus anggota
        authorization_service.require_admin(
            db,
            workspace_id,
            requester_id,
        )
        
        target_member = workspace_mamber_repository.get_member(
            db,
            workspace_id,
            target_user_id,
        )
        
        if not target_member:
            raise ValueError(
                "Anggota tidak ditemukan"
            )
        # Tidak boleh menghapus owner
        if target_member.role == "owner":
            raise ValueError(
                "Owner tidak dapat dihapus dari workspace"
            )
            
        # Admin tidak boleh menghapus admin lain
        if (
            request.role == "admin" and target_member.role == "admin"
        ):
            raise PermissionError(
                "Admin tidak dapat menghapus admin lain"
            )
        
        workspace_mamber_repository.delete_member(
            db,
            target_member,
        )
        
        db.commit()
        
    except Exception:
        db.rollback()
        raise
        

        
