import { Link } from "react-router";
function BookCard({ book }){
    return(
        <div className="book-card">
            <h3>{book.title}</h3>

            <p>Author: {book.author}</p>

            <p>ISBN: {book.isbn}</p>

            <p>Available Copies: {book.availableCopies}</p>

             <Link to={`/books/${book.id}`}>
                View Details
            </Link>

        </div>
    );
}

export default BookCard