
from sqlalchemy import (
    Integer,
    String,
    Identity,
    ForeignKey,
    CheckConstraint,
    Index
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Book(Base):
    __tablename__ = "books"

    __table_args__ = (
        CheckConstraint(
            "total_copies >= 0",
            name="books_total_copies_check"
        ),
        CheckConstraint(
            "available_copies >= 0",
            name="books_available_copies_check"
        ),
        CheckConstraint(
            "available_copies <= total_copies",
            name="chk_available_copies"
        ),
        Index("idx_books_title", "title"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True
    )

    isbn: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    author_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("authors.id", name="fk_books_author"),
        nullable=False
    )

    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categories.id", name="fk_books_category"),
        nullable=False
    )

    total_copies: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    available_copies: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    published_year: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    author: Mapped["Author"] = relationship(
        back_populates="books"
    )

    category: Mapped["Category"] = relationship(
        back_populates="books"
    )

    borrow_records: Mapped[list["BorrowRecord"]] = relationship(
        back_populates="book"
    )
