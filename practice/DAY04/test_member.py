from member import Member


def test_borrow_book():
    member = Member("M001", "Syed")
    member.borrow_book("080442957X")
    assert "080442957X" in member.borrowed_books

def test_return_book():
    member = Member("M001", "Syed")
    member.borrowed_books.append("080442957X")
    member.return_book("080442957X")
    assert "080442957X" not in member.borrowed_books