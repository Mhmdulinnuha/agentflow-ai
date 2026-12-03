
from sqlalchemy.orm import Session

from app.models.workspace_member import WorkspaceMember
from app.repositories import workspace_mamber_repository


def get_workspace_member(
    db: Session,
    workspace_id: int,
    user_id: int,
) -> WorkspaceMember:
    """
    Memastikan user merupakan anggota workspace.
    """

    member = workspace_member_repository.get_member(
        db=db,
        workspace_id=workspace_id,
        user_id=user_id,
    )

    if not member:
        raise PermissionError(
            "Kamu bukan anggota workspace ini"
        )

    return member


def require_roles(
    db: Session,
    workspace_id: int,
    user_id: int,
    allowed_roles: list[str],
) -> WorkspaceMember:
    """
    Memeriksa apakah role user diizinkan.
    """

    member = get_workspace_member(
        db=db,
        workspace_id=workspace_id,
        user_id=user_id,
    )

    if member.role not in allowed_roles:
        raise PermissionError(
            "Kamu tidak memiliki izin untuk melakukan tindakan ini"
        )

    return member


def require_owner(
    db: Session,
    workspace_id: int,
    user_id: int,
) -> WorkspaceMember:
    """
    Hanya owner yang boleh melakukan tindakan.
    """

    return require_roles(
        db=db,
        workspace_id=workspace_id,
        user_id=user_id,
        allowed_roles=["owner"],
    )


def require_admin(
    db: Session,
    workspace_id: int,
    user_id: int,
) -> WorkspaceMember:
    """
    Owner dan admin diperbolehkan.
    """

    return require_roles(
        db=db,
        workspace_id=workspace_id,
        user_id=user_id,
        allowed_roles=["owner", "admin"],
    )


def require_member(
    db: Session,
    workspace_id: int,
    user_id: int,
) -> WorkspaceMember:
    """
    Semua anggota workspace diperbolehkan.
    """

    return require_roles(
        db=db,
        workspace_id=workspace_id,
        user_id=user_id,
        allowed_roles=["owner", "admin", "member"],
    )
