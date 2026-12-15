
from datetime import date
from decimal import Decimal

from sqlalchemy import (
    Integer,
    Date,
    Numeric,
    Identity,
    ForeignKey,
    CheckConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class BorrowRecord(Base):
    __tablename__ = "borrow_records"

    __table_args__ = (
        CheckConstraint(
            "due_on >= borrowed_on",
            name="chk_due_date"
        ),
        CheckConstraint(
            "returned_on IS NULL OR returned_on >= borrowed_on",
            name="chk_return_date"
        ),
        CheckConstraint(
            "fine >= 0",
            name="borrow_records_fine_check"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True
    )

    book_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("books.id", name="fk_borrow_records_book"),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", name="fk_borrow_records_user"),
        nullable=False
    )

    borrowed_on: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    due_on: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    returned_on: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    fine: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        server_default=text("0.00")
    )

    book: Mapped["Book"] = relationship(
        back_populates="borrow_records"
    )

    user: Mapped["User"] = relationship(
        back_populates="borrow_records"
    )
