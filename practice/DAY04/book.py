class Book:
    def __init__(self,isbn,title,author,total_copies):
        if total_copies <= 0:
            raise ValueError("Total copies must be greater than zero.")
        self.isbn=isbn
        self.title=title
        self.author=author
        self.total_copies=total_copies
        self.available_copies=total_copies
