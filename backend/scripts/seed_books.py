from app.db.database import SessionLocal
from app.models.book import Book
from app.models.author import Author
from app.models.category import Category

TOTAL_BOOKS = 10_000
BATCH_SIZE =  1_000

def generate_isbn10(number: int) -> str:

    body = f"{number:09d}"

    total = sum(
        int(digit) * (10 - index) for index, digit in enumerate(body)
    )

    check_value = (11 - total % 11) % 11

    check_digit = "X" if check_value == 10 else str(check_value)

    return body + check_digit

def seed_books():

    db = SessionLocal()

    try:
        author = db.query(Author).order_by(Author.id).first()
        category = db.query(Category).order_by(Category.id).first()

        if author is None or category is None:
            raise RuntimeError(
                "Create at least one author and category first."
            )

        existing_isbns = {
            row[0] for row in db.query(Book.isbn).all()
        }

        batch = []
        inserted = 0
        skipped = 0

        for i in range(1, TOTAL_BOOKS+1):

            isbn = generate_isbn10(i)

            if isbn in existing_isbns:
                skipped += 1
                continue

            book = Book(
                isbn=isbn,
                title=f"Performance Test Book {i:05d}",
                author_id = author.id,
                category_id = category.id,
                total_copies=5,
                available_copies=5
            )

            batch.append(book)

            if len(batch) == BATCH_SIZE:
                db.add_all(batch)
                db.flush()
                inserted += len(batch)
                batch.clear()

        if batch:
            db.add_all(batch)
            inserted += len(batch)

        db.commit()

        print("Book seeding completed!")
        print(f"New books inserted: {inserted}")
        print(f"Existing books skipped: {skipped}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_books()

    


