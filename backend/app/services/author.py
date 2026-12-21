from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorUpdate


def create_author(db: Session, author_data: AuthorCreate):
    new_author = Author(**author_data.model_dump())

    db.add(new_author)
    db.commit()
    db.refresh(new_author)

    return new_author

def get_all_authors(db: Session):
    return db.query(Author).all()

def get_author_by_id(db: Session, author_id: int):
    author = db.get(Author, author_id)

    if author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )
    return author

def update_author(db:Session, author_id: int, author_data: AuthorUpdate):
    author = get_author_by_id(db, author_id)

    update_data = author_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(author, key, value)

    db.commit()
    db.refresh(author)

    return author

def delete_author(db: Session, author_id: int):
    author = get_author_by_id(db,author_id)

    try:
        db.delete(author)
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete author because books are associated with this author"
        )