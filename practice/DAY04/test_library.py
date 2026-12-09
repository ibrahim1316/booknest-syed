import pytest
from library import Library
from book import Book
from member import Member
from exceptions import BookNotAvailableError


def test_add_book():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)

    library.add_book(book)

    assert "080442957X" in library.books


def test_add_duplicate_book():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)

    library.add_book(book)

    with pytest.raises(ValueError):
        library.add_book(book)


def test_add_invalid_book():
    library = Library()
    book = Book("0804429574", "Java", "James", 2)

    with pytest.raises(ValueError):
        library.add_book(book)


def test_list_books():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)

    library.add_book(book)

    assert book in library.list_books()


def test_add_member():
    library = Library()
    member = Member("M001", "Syed")

    library.add_member(member)

    assert "M001" in library.members


def test_add_duplicate_member():
    library = Library()
    member = Member("M001", "Syed")

    library.add_member(member)

    with pytest.raises(ValueError):
        library.add_member(member)


def test_borrow_book():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)
    member = Member("M001", "Syed")

    library.add_book(book)
    library.add_member(member)

    library.borrow_book("080442957X", "M001")

    assert book.available_copies == 1
    assert "080442957X" in member.borrowed_books


def test_borrow_book_not_found():
    library = Library()
    member = Member("M001", "Syed")
    library.add_member(member)

    with pytest.raises(ValueError):
        library.borrow_book("1234567890", "M001")


def test_borrow_member_not_found():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)
    library.add_book(book)

    with pytest.raises(ValueError):
        library.borrow_book("080442957X", "M001")


def test_borrow_unavailable_book():
    library = Library()
    book = Book("080442957X", "Python", "Van", 1)
    member = Member("M001", "Syed")

    library.add_book(book)
    library.add_member(member)

    library.borrow_book("080442957X", "M001")

    with pytest.raises(BookNotAvailableError):
        library.borrow_book("080442957X", "M001")


def test_return_book():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)
    member = Member("M001", "Syed")

    library.add_book(book)
    library.add_member(member)

    library.borrow_book("080442957X", "M001")
    library.return_book("080442957X", "M001")

    assert book.available_copies == 2
    assert "080442957X" not in member.borrowed_books


def test_return_book_not_borrowed():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)
    member = Member("M001", "Syed")

    library.add_book(book)
    library.add_member(member)

    with pytest.raises(ValueError):
        library.return_book("080442957X", "M001")


def test_remove_member():
    library = Library()
    member = Member("M001", "Syed")

    library.add_member(member)
    library.remove_member("M001")

    assert "M001" not in library.members


def test_remove_member_not_found():
    library = Library()

    with pytest.raises(ValueError):
        library.remove_member("M001")


def test_remove_member_with_borrowed_books():
    library = Library()
    book = Book("080442957X", "Python", "Van", 2)
    member = Member("M001", "Syed")

    library.add_book(book)
    library.add_member(member)
    library.borrow_book("080442957X", "M001")

    with pytest.raises(ValueError):
        library.remove_member("M001")


def test_list_members():
    library = Library()
    member = Member("M001", "Syed")

    library.add_member(member)

    assert member in library.list_members()
