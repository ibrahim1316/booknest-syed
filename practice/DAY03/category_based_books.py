def main():
    books = [
        {"name":"Python Basics","author":"Jhon","category":"programming"},
        {"name":"Java","author":"James","category":"programming"},
        {"name":"Life Basics","author":"someone","category":"My Self"},
        {"name":"C","author":"William","category":"programming"}
    ]

    result = category_based_books(books)
    print(result)


def category_based_books(books):
    """This function returns the list of books divided based on category."""
    result={}
    for book in books:
        category = book.get("category")

        if category in result:
            result[category].append(book.get("name"))
        else:
            result[category]=[book.get("name")]
    return result


main()