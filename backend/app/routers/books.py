from fastapi import APIRouter,status
from app.schemas.book import BookCreate

router = APIRouter()

books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John",
        "category": "Programming"
    },
    {
        "id": 2,
        "title": "Java Programming",
        "author": "David",
        "category": "Programming"
    },
    {
        "id": 3,
        "title": "SQL Fundamentals",
        "author": "John",
        "category": "Database"
    }
]


@router.get("/{book_id}")
async def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"message":"Book Not Found"}


@router.get("/")
async def get_books(
    author: str | None = None,
    category: str | None = None,
    limit: int = 10
):
    result = books

    if author:
        result = [
            book for book in result
            if book["author"].lower() == author.lower()
        ]

    if category:
        result = [
            book for book in result
            if book["category"].lower() == category.lower()
        ]

    return result[:limit]

@router.post("/",status_code=status.HTTP_201_CREATED)
async def add_book(book : BookCreate):
    new_book = {
        "id" : max(b["id"] for b in books)+1,
        **book.model_dump()
    }

    books.append(new_book)
    return new_book
