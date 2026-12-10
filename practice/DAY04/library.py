from exceptions import BookNotAvailableError
import logging

logger = logging.getLogger(__name__)


class Library:
    def __init__(self):
        self.books={}
        self.members={}

    def add_book(self,book):
        """This function is used to add book to the library."""
        if book.isbn in self.books:
            logger.warning("Book already exists: %s",book.isbn)
            raise ValueError("Book already exists.")
        if book.is_valid_isbn10():
            self.books[book.isbn]=book
            logger.info("Book added successfully: %s",book.isbn)
        else:
            logger.warning("Invalid ISBN: %s",book.isbn)
            raise ValueError("Invalid ISBN.")


    def list_books(self):
        """This function list all the books present in the library."""
        logger.debug("Listing all books.")
        return list(self.books.values())


    def borrow_book(self,isbn, member_id):
        """This function is used for borrowing a book from library."""
        if isbn not in self.books:
            logger.warning("Book not found: %s",isbn)
            raise ValueError("Book not found")

        if member_id not in self.members:
            logger.warning("Member not found: %s",member_id)
            raise ValueError("Member not found")

        book = self.books[isbn]

        if book.available_copies == 0:
            logger.warning("No copies available: %s",isbn)
            raise BookNotAvailableError("No copies available.")
        
        book.available_copies-=1
        self.members[member_id].borrow_book(isbn)
        logger.info("Book borrowed successfully: %s",isbn) #objects collaborating with each other


    def return_book(self,isbn,member_id):
        """This function is used to return the borrowed book to the library."""
        if isbn not in self.books:
            logger.warning("Book not found: %s",isbn)
            raise ValueError("Book not found")
        if member_id not in self.members:
            logger.warning("Member not found: %s",member_id)
            raise ValueError("Member not found")

        member = self.members[member_id]

        if isbn not in member.borrowed_books:
            logger.warning("Member %s has not borrowed the book %s",member_id,isbn)
            raise ValueError("This person has not borrowed the book")
        
        member.return_book(isbn)
        self.books[isbn].available_copies += 1 
        logger.info("Book returned successfully: %s",isbn)

    def add_member(self,member):
        """This function is used to add a member to library."""
        if member.member_id in self.members:
            logger.warning("Member already exists: %s",member.member_id)
            raise ValueError("Member already exists.")
        self.members[member.member_id]=member
        logger.info("Member added successfully: %s",member.member_id)

    def remove_member(self,member_id):
        """This function is used to remove a member from library."""
        if member_id not in self.members:
            logger.warning("There is no such member: %s",member_id)
            raise ValueError("There is no such member.")
        member=self.members[member_id]
        if member.borrowed_books:
            logger.warning("Member has borrowed books return them first: %s",member_id)
            raise ValueError("Member has borrowed books return them first.")
        del self.members[member_id]
        logger.info("Member removed successfully: %s",member_id)

    def list_members(self):
        """This function is used to list all members present in library."""
        logger.debug("Listing all members.")
        return self.members.values()



    
        

    
            

