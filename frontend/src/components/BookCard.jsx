import { Link } from "react-router";
function BookCard({ book, onDelete, canManageBooks }){
    return(
        <div className="book-card">
            <h3>{book.title}</h3>

            <p>Author: {book.author.name}</p>

            <p>ISBN: {book.isbn}</p>

            <p>Category: {book.category.name}</p>

            <p>Available Copies: {book.available_copies}</p>

             <Link to={`/books/${book.id}`}>
                View Details
            </Link>

            {canManageBooks && (
                <>
                <Link to={`/books/${book.id}/edit`}>
                    Edit
                </Link>

                <button onClick={()=>onDelete(book.id)}>
                    Delete
                </button>
                </>
            )}

        </div>
    );
}

export default BookCard