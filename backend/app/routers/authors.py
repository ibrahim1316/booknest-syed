from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.author import AuthorCreate,AuthorUpdate,AuthorResponse
from app.services import author as author_service

from app.core.dependencies import get_current_user, require_role
from app.models.user import User

router = APIRouter()

@router.post(
    "/",
    response_model=AuthorResponse,
    status_code=status.HTTP_201_CREATED
)
def create_author(
    author_data: AuthorCreate,
    db: Session =  Depends(get_db),
    current_user: User = Depends(require_role("librarian"))
):
    return author_service.create_author(db,author_data)


@router.get("/", response_model=list[AuthorResponse])
def get_authors(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return author_service.get_all_authors(db)


@router.get("/{author_id}",response_model=AuthorResponse)
def get_author(
    author_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return author_service.get_author_by_id(db,author_id)

@router.patch("/{author_id}",response_model=AuthorResponse)
def update_author(
    author_id: int,
    author_data: AuthorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("librarian"))
):
    return author_service.update_author(db,author_id,author_data)

@router.delete("/{author_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_author(
    author_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("librarian"))
):
    author_service.delete_author(db,author_id)
