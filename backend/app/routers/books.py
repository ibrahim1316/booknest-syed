from fastapi import APIRouter, Depends, status, Query

from sqlalchemy.orm import Session

from typing import Literal

from app.db.database import get_db
from app.schemas.book import BookCreate, BookResponse, BookUpdate, BookListResponse
from app.services import book as book_service
from app.core.dependencies import get_current_user, require_role
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(book_data: BookCreate,db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    return book_service.create_book(db,book_data)



@router.get("/",response_model=BookListResponse)
def get_books(
    page: int = Query(1, ge=1),
    size: int = Query(10,ge=1,le=50),
    search: str | None = None,
    category_id: int | None = None,
    available_only: bool = False,
    sort_by: Literal["title", "newest"] = "newest",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return book_service.get_all_books(db,search,category_id,available_only,sort_by,page,size)



@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session=Depends(get_db), current_user: User = Depends(get_current_user)):
    return book_service.get_book_by_id(db,book_id)



@router.patch("/{book_id}",response_model=BookResponse)
def update_book(book_id: int, book_data: BookUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    return book_service.update_book(db,book_id,book_data)


@router.delete("/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int,db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    book_service.delete_book(db,book_id)

    

