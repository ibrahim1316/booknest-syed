from book import Book
import pytest

book1=Book("080442957X","Python","Van",3)
book2=Book("0804429574","Java","James",2)

def test_is_valid_isbn10(): 
    assert Book.is_valid_isbn10(book1) == True

def test_is_not_valid_isbn10():
    return Book.is_valid_isbn10(book2) == False

def test_invalid_total_copies():
    with pytest.raises(ValueError):
        Book("080442957X", "Python", "Van", 0)
    

