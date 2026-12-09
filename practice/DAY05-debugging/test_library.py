"""Tests for library.py - DO NOT change this file. Fix library.py until all tests pass."""
from datetime import date, timedelta

import pytest

from library import Book, BookNotAvailableError, Library, Member, is_valid_isbn10, late_fine

START = date(2026, 12, 1)


def make_library():
    lib = Library()
    lib.add_book(Book("0-306-40615-2", "Clean Code Basics", "R. Martin", copies=1))
    lib.add_book(Book("0-8044-2957-X", "Python for Beginners", "A. Rao", copies=5))
    lib.add_member(Member(1, "Asha"))
    lib.add_member(Member(2, "Ravi"))
    return lib


def test_isbn_valid_codes():
    assert is_valid_isbn10("0-306-40615-2")
    assert is_valid_isbn10("0-8044-2957-X")


def test_isbn_invalid_codes():
    assert not is_valid_isbn10("0-306-40615-3")
    assert not is_valid_isbn10("12345")


def test_late_fine_first_week():
    assert late_fine(0) == 0
    assert late_fine(3) == 6
    assert late_fine(7) == 14


def test_late_fine_after_first_week():
    assert late_fine(10) == 29


def test_late_fine_is_capped():
    assert late_fine(100) == 200


def test_members_do_not_share_loans():
    a = Member(10, "A")
    b = Member(11, "B")
    a.loans.append("something")
    assert b.loans == []


def test_cannot_borrow_when_no_copy_left():
    lib = make_library()
    lib.borrow(1, "0-306-40615-2", today=START)
    with pytest.raises(BookNotAvailableError):
        lib.borrow(2, "0-306-40615-2", today=START)
    assert lib.books["0-306-40615-2"].available_copies == 0


def test_loan_limit_is_three():
    lib = make_library()
    for _ in range(3):
        lib.borrow(1, "0-8044-2957-X", today=START)
    with pytest.raises(BookNotAvailableError):
        lib.borrow(1, "0-8044-2957-X", today=START)


def test_return_on_time_has_no_fine():
    lib = make_library()
    lib.borrow(1, "0-8044-2957-X", today=START)
    assert lib.return_book(1, "0-8044-2957-X", today=START + timedelta(days=9)) == 0


def test_return_late_has_fine():
    lib = make_library()
    lib.borrow(1, "0-8044-2957-X", today=START)
    assert lib.return_book(1, "0-8044-2957-X", today=START + timedelta(days=24)) == 29


def test_search_is_case_insensitive():
    lib = make_library()
    assert lib.search("PYTHON") == ["Python for Beginners"]


def test_save_and_load_keeps_available_copies(tmp_path):
    lib = make_library()
    lib.borrow(1, "0-8044-2957-X", today=START)
    path = tmp_path / "books.json"
    lib.save(path)

    fresh = Library()
    fresh.load(path)
    assert fresh.books["0-8044-2957-X"].available_copies == 4


def test_load_missing_file_gives_empty_library(tmp_path):
    lib = Library()
    lib.load(tmp_path / "does_not_exist.json")
    assert lib.books == {}
