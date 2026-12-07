def main():
    isbns = ["101","102","103","101","105","102","104"]
    result = remove_duplicate_isbn(isbns)
    print(result)

def remove_duplicate_isbn(isbns):
    """This function returns the unique ISBN values."""
    seen = set()
    unique = []

    for isbn in isbns:
        if isbn in seen:
            continue
        else:
            seen.add(isbn)
            unique.append(isbn)
    return unique

main()
