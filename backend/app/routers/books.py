from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.book import BookCreate, BookResponse, BookUpdate
from app.services import book as book_service

from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(book_data: BookCreate,db: Session = Depends(get_db)):
    return book_service.create_book(db,book_data)



@router.get("/",response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return book_service.get_all_books(db)



@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session=Depends(get_db)):
    return book_service.get_book_by_id(db,book_id)



@router.patch("/{book_id}",response_model=BookResponse)
def update_book(book_id: int, book_data: BookUpdate, db: Session = Depends(get_db)):
    return book_service.update_book(db,book_id,book_data)


@router.delete("/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int,db: Session = Depends(get_db)):
    book_service.delete_book(db,book_id)

    

