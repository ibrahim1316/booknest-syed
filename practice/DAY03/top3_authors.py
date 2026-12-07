def main():
    books = [
        {"name":"Book1","author":"John"},
        {"name":"Book2","author":"John"},
        {"name":"Book3","author":"Robert"},
        {"name":"Book4","author":"William"},
        {"name":"Book5","author":"John"},
        {"name":"Book6","author":"Robin"},
        {"name":"Book7","author":"John"},
        {"name":"Book8","author":"Robin"}
    ]
    result = top3_authors(books)
    result=sorted(result.items(), key = lambda item : item[1], reverse = True)
    print(result[:3])

def top3_authors(books):
    """This function returns top 3 authors based on number of books they published."""
    result={}

    for book in books:
        author = book.get("author")

        if author in result:
            result[author]=result.get(author)+1
        else:
            result[author]=1
    return result

main()

