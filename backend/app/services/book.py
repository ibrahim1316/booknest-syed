from sqlalchemy.orm import Session, selectinload
from fastapi import HTTPException, status
from typing import Literal

from app.models.book import Book
from app.schemas.book import BookCreate,BookUpdate

from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_
# from sqlalchemy.orm import joinedload

from app.models.author import Author
from app.models.category import Category
from app.core.cache import catalog_cache

def get_book_with_relationships(db: Session, book_id: int):
    return (
        db.query(Book)
        .options(
            selectinload(Book.author),
            selectinload(Book.category)
        )
        .filter(Book.id == book_id)
        .first()
    )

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

        catalog_cache.clear()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation. Check author_id and category_id."
        )

    return get_book_with_relationships(db, new_book.id)



def get_all_books(db: Session, 
                  search: str | None = None, 
                  category_id: int | None = None, 
                  available_only: bool =False, 
                  sort_by: str = "newest",
                  page: int = 1,
                  size: int =10):

    query = db.query(Book)

    if search:
        query = query.join(Author).filter(
            or_(
                Book.title.ilike(f"%{search}%"),
                Author.name.ilike(f"%{search}%")
            )
        )

    if category_id is not None:
        query = query.filter(Book.category_id == category_id)

    if available_only:
        query = query.filter(Book.available_copies > 0)

    if sort_by == "title":
        query = query.order_by(Book.title.asc())

    if sort_by == "newest":
        query = query.order_by(Book.id.desc())

    total = query.count()

    offset = (page-1)*size

    # used for normal loading(lazy)
    # books = query.offset(offset).limit(size).all()

    # used to solve the N+1 problem with selectinload
    books = (query
             .options(
                selectinload(Book.author),
                selectinload(Book.category)
            ).offset(offset).limit(size).all())

    # used to solve the N+1 problem with joinedload
    # books = (query.options(
    #         joinedload(Book.author),
    #         joinedload(Book.category)
    
    #     ).offset(offset).limit(size).all())


    return {
        "items" : books,
        "total" : total,
        "page" : page,
        "size" : size
    }




def get_book_by_id(db: Session,book_id: int):

    book = get_book_with_relationships(db, book_id)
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

        catalog_cache.clear()

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation"  
        )

    return get_book_with_relationships(db, book.id)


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

        catalog_cache.clear()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Database constraint violation"
            )
