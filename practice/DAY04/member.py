class Member:
    def __init__(self,member_id,name):
        self.member_id=member_id
        self.name=name
        self.borrowed_books=[]

    def borrow_book(self,isbn):
        """This function is used to add the book's isbn to the borrowed list."""
        self.borrowed_books.append(isbn)

    def return_book(self,isbn):
        """This function is used to remove the book's isbn from the borrowed list."""
        self.borrowed_books.remove(isbn)

    