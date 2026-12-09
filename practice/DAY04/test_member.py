from member import Member

member = Member("M001", "Syed")

def test_borrow_book():
    member.borrow_book("080442957X")
    assert "080442957X" in member.borrowed_books

def test_return_book():
    member.borrowed_books.append("080442957X")
    member.return_book("080442957X")
    assert "080442957X" not in member.borrowed_books