"""BookNest - mini library module (Day 5 Debugging Drill).

Run the demo:   python library.py
Run the tests:  python -m pytest -v
"""
import json
from datetime import date, timedelta

LOAN_DAYS = 14
MAX_ACTIVE_LOANS = 3
FINE_FIRST_WEEK = 2      # rupees per day for late days 1-7
FINE_AFTER_WEEK = 5      # rupees per day from late day 8
MAX_FINE = 200


class BookNotAvailableError(Exception):
    """Raised when a book cannot be borrowed."""


class Book:
    def __init__(self, isbn, title, author, copies=1):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = copies
        self.available_copies = copies


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.loans = []


def is_valid_isbn10(code):
    """Return True if code is a valid ISBN-10 (hyphens allowed, last char may be 'X')."""
    code = code.replace("-", "")
    if len(code) != 10:
        return False
    total = 0
    for i, ch in enumerate(code):
        if ch.isdigit():
            value = int(ch)
        elif ch in "Xx" and i == 9:
            value = 10
        else:
            return False
        total += value * (10 - i)
    # FIX 1: ISBN-10 checksum must be divisible by 11.
    return total % 11 == 0


def late_fine(days_late):
    """Rs 2/day for the first 7 late days, Rs 5/day after that, never more than Rs 200."""
    if days_late <= 0:
        return 0
    if days_late <= 7:
        return days_late * FINE_FIRST_WEEK
    # FIX 2: Charge the after-week rate only for days beyond the first 7 days.
    fine = 7 * FINE_FIRST_WEEK + ((days_late-7) * FINE_AFTER_WEEK)
    # FIX 3: The fine must not exceed the maximum fine limit.
    return min(fine, MAX_FINE)


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        if book.isbn in self.books:
            existing = self.books[book.isbn]
            existing.total_copies += book.total_copies
            existing.available_copies += book.total_copies
        else:
            self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def borrow(self, member_id, isbn, today=None):
        """Lend one copy to a member. Returns the due date."""
        today = today or date.today()
        member = self.members[member_id]
        book = self.books[isbn]
         # FIX 6: Reject borrowing when the member already has 3 active loans.
        if len(member.loans) >= MAX_ACTIVE_LOANS:
            raise BookNotAvailableError("Loan limit reached")
        # FIX 5: Reject borrowing when no copies are available.
        if book.available_copies <= 0:
            raise BookNotAvailableError(f"'{book.title}' is not available")
        book.available_copies -= 1
        due = today + timedelta(days=LOAN_DAYS)
        member.loans.append({"isbn": isbn, "due": due})
        return due

    def return_book(self, member_id, isbn, today=None):
        """Take a copy back. Returns the fine in rupees (0 when on time)."""
        today = today or date.today()
        member = self.members[member_id]
        for loan in member.loans:
            if loan["isbn"] == isbn:
                member.loans.remove(loan)
                self.books[isbn].available_copies += 1
                # FIX 7: Calculate lateness as the return date minus the due date.
                days_late = ( today-loan["due"] ).days
                return late_fine(days_late)
        raise ValueError("This member has not borrowed this book")

    def search(self, text):
        """Case-insensitive search in book titles. Returns a list of titles."""
        text = text.lower()
        # FIX 8: Compare lowercase search text with lowercase book titles.
        return [b.title for b in self.books.values() if text in b.title.lower()]

    def books_by_author(self):
        result = {}
        for b in self.books.values():
            result.setdefault(b.author, []).append(b.title)
        return result

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump([vars(b) for b in self.books.values()], f, indent=2)

    def load(self, path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        for item in data:
            book = Book(item["isbn"], item["title"], item["author"], item["total_copies"])
            # FIX 9: Restore the saved available-copy count, not the total-copy count.
            book.available_copies = item["available_copies"]
            self.books[book.isbn] = book


def main():
    lib = Library()
    lib.add_book(Book("0-306-40615-2", "Clean Code Basics", "R. Martin", copies=2))
    lib.add_book(Book("0-8044-2957-X", "Python for Beginners", "A. Rao"))
    asha = Member(1, "Asha")
    ravi = Member(2, "Ravi")
    lib.add_member(asha)
    lib.add_member(ravi)

    start = date(2026, 12, 1)
    lib.borrow(1, "0-306-40615-2", today=start)
    print("Asha loans:", len(asha.loans), "| Ravi loans:", len(ravi.loans))

    fine = lib.return_book(1, "0-306-40615-2", today=start + timedelta(days=24))
    print("Fine for 10 days late: Rs", fine)
    print("Search 'python':", lib.search("python"))
    print("ISBN 0-306-40615-2 valid?", is_valid_isbn10("0-306-40615-2"))


if __name__ == "__main__":
    main()
