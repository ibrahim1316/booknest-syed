
import { Link, useParams } from "react-router";

const books = [
  {
    id: 1,
    title: "Clean Code",
    author: "Robert C. Martin",
    isbn: "9780132350884",
    category: "Programming",
    available_copies: 5,
    total_copies: 10,
    published_year: 2008,
  },
  {
    id: 2,
    title: "Atomic Habits",
    author: "James Clear",
    isbn: "9780735211292",
    category: "Self Help",
    available_copies: 3,
    total_copies: 8,
    published_year: 2018,
  },
];

function BookDetails() {
  const { id } = useParams();

  const book = books.find((item) => item.id === Number(id));

  if (!book) {
    return <h2>Book not found</h2>;
  }

  return (
    <div>
      <h1>{book.title}</h1>

      <p>Author: {book.author}</p>
      <p>ISBN: {book.isbn}</p>
      <p>Category: {book.category}</p>
      <p>Published Year: {book.published_year}</p>
      <p>
        Available Copies: {book.available_copies} / {book.total_copies}
      </p>

      <Link to={`/books/${book.id}/edit`}>Edit Book</Link>
    </div>
  );
}

export default BookDetails;
