from book import Book
from member import Member
from library import Library
from exceptions import BookNotAvailableError
import logging

logger = logging.getLogger(__name__)

def display_menu():
    print("======Welcome to BookNest======")
    print("Choose an option")
    print("1.Add Book")
    print("2.List All Books")
    print("3.Borrow Book")
    print("4.Return Book")
    print("5.Add Member")
    print("6.Remove Member")
    print("7.List All Members")
    print("8.Exit")

def main():
    library=Library()
    logger.info("BookNest application started.")
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        try:
            match choice:
                case "1":
                    isbn=input("Enter ISBN: ")
                    title=input("Enter Title: ")
                    author=input("Enter Author: ")
                    total_copies=int(input("Enter Total Copies: "))
                    book = Book(isbn,title,author,total_copies)
                    library.add_book(book)
                    print("Book Added Successfully.")
                case "2":
                    books=library.list_books()
                    if not books:
                        print("No Available Books.")
                    else:
                        for book in books:
                            print(
                                f"ISBN : {book.isbn}, "
                                f"Title : {book.title}, "
                                f"Author : {book.author}, "
                                f"Available : {book.available_copies}"
                                )
                case "3":
                    isbn=input("Enter ISBN: ")
                    member_id=input("Enter Member Id: ")

                    library.borrow_book(isbn,member_id)
                    print("Book Borrowed Successfully.")

                case "4":
                    isbn=input("Enter ISBN: ")
                    member_id=input("Enter Member Id: ")
                    
                    library.return_book(isbn,member_id)
                    print("Book Returned Successfully.")

                case "5":
                    member_id=input("Enter Member Id: ")
                    name=input("Enter the name: ")
                    member=Member(member_id,name)
                    library.add_member(member)
                    print("Member added successfully.")

                case "6":
                    member_id=input("Enter the Member Id to remove: ")

                    library.remove_member(member_id)
                    print("Member removed successfully.")

                case "7":
                    members=library.list_members()
                    if not members:
                        print("No members are present")
                    else:
                        for member in members:
                            print(
                                f"Member id: {member.member_id}, "
                                f"Name: {member.name}"
                            )
     
                case "8":
                    logger.info("BookNest application closed.")
                    print("Thank you for using BookNest.")
                    break
                case _:
                    print("Invalid Input.")
                    logger.warning("Invalid menu choice: %s",choice)           

        except (ValueError,BookNotAvailableError) as error:
            logger.error("CLI operation failed: %s",error)
            print(f"Error: {error}")

if __name__ == "__main__":
    logging.basicConfig(
        filename="booknest.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )
    main()
