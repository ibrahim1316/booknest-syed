from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.book import Book
from app.schemas.book import BookCreate,BookUpdate

from sqlalchemy.exc import IntegrityError

from app.models.author import Author
from app.models.category import Category


def create_book(db: Session, book_data: BookCreate):

    author = db.get(Author, book_data.author_id)

    if author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )


    category = db.get(Category, book_data.category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    existing_book = db.query(Book).filter(
        Book.isbn == book_data.isbn
    ).first()

    if existing_book:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Book with this ISBN already exists"
        )

    new_book = Book(
        **book_data.model_dump(),
        available_copies=book_data.total_copies
    )

    try:
        db.add(new_book)
        db.commit()
        db.refresh(new_book)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation. Check author_id and category_id."
        )

    return new_book



def get_all_books(db: Session):
    return db.query(Book).all()



def get_book_by_id(db: Session,book_id: int):

    book = db.get(Book,book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    return book


def update_book(db: Session, book_id: int, book_data: BookUpdate):

    book = db.get(Book,book_id)

    if book is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="Book  not found"
        )
    
    update_data = book_data.model_dump(exclude_unset=True)

    if "author_id" in update_data:
        author = db.get(Author, update_data["author_id"])

        if author is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Author not found"
            )


    if "category_id" in update_data:
        category = db.get(Category, update_data["category_id"])

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

    if "isbn" in update_data:
        existing_book = db.query(Book).filter(
            Book.isbn == update_data["isbn"],
            Book.id != book_id
        ).first()

        if existing_book:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Book with this ISBN already exists"
            )

    try:
        for key, value in update_data.items():
            setattr(book,key,value)

        db.commit()
        db.refresh(book)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation"  
        )

    return book


def delete_book(db: Session, book_id: int):

    book = db.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )

    try:
        db.delete(book)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation"
            )
