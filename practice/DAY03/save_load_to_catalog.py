import json

def main():
    books=[
        {"name":"Python","author":"van"},
        {"name":"java","author":"james"},
        {"name":"My Self","author":"me"}
    ]

    save_catalog(books)
    result=load_catalog()
    print(result)

def save_catalog(books):
    """This function dump the data into the .json file."""
    with open("books.json","w") as file:
        json.dump(books,file)

def load_catalog():
    """This function load and return the .json file data."""
    try:
        with open("books.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Invalid File")
        return []
main()
