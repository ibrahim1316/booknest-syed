from fastapi import APIRouter, Depends, status, Query, Response

from sqlalchemy.orm import Session

from typing import Literal

from app.db.database import get_db
from app.schemas.book import BookCreate, BookResponse, BookUpdate, BookListResponse
from app.services import book as book_service
from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.core.cache import catalog_cache


router = APIRouter()

@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(book_data: BookCreate,db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    return book_service.create_book(db,book_data)



@router.get("/",response_model=BookListResponse)
def get_books(
    response: Response,
    page: int = Query(1, ge=1),
    size: int = Query(10,ge=1,le=50),
    search: str | None = None,
    category_id: int | None = None,
    available_only: bool = False,
    sort_by: Literal["title", "newest"] = "newest",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):

    cache_key = (
        page,
        size,
        search,
        category_id,
        available_only,
        sort_by
    )

    cached_result = catalog_cache.get(cache_key)

    if cached_result is not None:
        response.headers["X-Cache"] = "HIT"
        return cached_result

    books = book_service.get_all_books(
        db,
        search,
        category_id,
        available_only,
        sort_by,
        page,
        size
    )

    books = BookListResponse.model_validate(books).model_dump(mode="json")

    catalog_cache.set(cache_key, books, ttl=60)

    response.headers["X-Cache"] = "MISS"

    return books



@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session=Depends(get_db), current_user: User = Depends(get_current_user)):
    return book_service.get_book_by_id(db,book_id)



@router.patch("/{book_id}",response_model=BookResponse)
def update_book(book_id: int, book_data: BookUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    return book_service.update_book(db,book_id,book_data)


@router.delete("/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int,db: Session = Depends(get_db), current_user: User = Depends(require_role("librarian"))):
    book_service.delete_book(db,book_id)

    

