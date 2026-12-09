class Book:
    def __init__(self,isbn,title,author,total_copies):
        if total_copies <= 0:
            raise ValueError("Total copies must be greater than zero.")
        self.isbn=isbn
        self.title=title
        self.author=author
        self.total_copies=total_copies
        self.available_copies=total_copies

    def is_valid_isbn10(self):
        if(len(self.isbn)!=10):
            return False
        s1=self.isbn[0:9]
        s2=self.isbn[9]

        for c in s1:
            if not c.isnumeric():
                return False
            
        if not (s2.isnumeric() or s2=='X'):
            return False

        sum=0
        for i in range(1,11):
            if(self.isbn[i-1]=='X'):
                sum=sum+(10*i)
            else:
                sum=sum+(int(self.isbn[i-1])*i)
        if sum % 11 != 0:
            return False

        return True