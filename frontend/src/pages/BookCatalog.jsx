import BookCard from "../components/BookCard";
import { useEffect, useState } from "react";
import { apiRequest } from "../services/api";
import Modal from "../components/Modal";
import { useAuth } from "../context/AuthContext";

function BookCatalog(){

  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [page, setPage] = useState(1);
  const [size] =useState(10);
  const [total, setTotal] = useState(0);

  const [selectedBookId, setSelectedBookId] = useState(null);

  const totalPages = Math.ceil(total / size);

  const {user} = useAuth();
  const canManageBooks = user?.role === "librarian";

  async function fetchBooks(){
    try{
      setLoading(true);
      setError(null);

      const data =await apiRequest(`/books/?page=${page}&size=${size}`);

      setBooks(data.items);
      setTotal(data.total);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchBooks();
  }, [page]);

  async function handleDelete(){
    try{
      await apiRequest(`/books/${selectedBookId}`,"DELETE");
      setSelectedBookId(null);
      fetchBooks();
    } catch(err){
      setError(err.message);
    }
  }

  

  if (loading){
    return <p>Loading books...</p>;
  }

  if(error){
    return <p className="error-message">{error}</p>
  }

  return (
      <div>
      <h1>Book Catalog</h1>

      {books.length === 0 ? (
        <p>No books available.</p>

      ) : (
        <div className="book-list">
        {books.map((book) => (
          <BookCard 
          key={book.id} 
          book={book} 
          onDelete={setSelectedBookId} 
          canManageBooks={canManageBooks}
          />
        ))}
      </div>
      )}

      <Modal
      isOpen={selectedBookId !== null}
      title="Delete Book"
      onClose={()=>setSelectedBookId(null)}
      onConfirm={handleDelete}>
        <p>Are you sure you want to delete this book?</p>
      </Modal>

      {totalPages > 0 && (
        <div className="pagination">
            <button 
            onClick={() => setPage(page-1)}
            disabled={page === 1}
            >Previous</button>

            <span>page {page} of {totalPages} </span>

            <button 
            onClick={() => setPage(page+1)}
            disabled={page >= totalPages}
            >Next</button>
        </div>
      )}
    </div>
  );
}

export default BookCatalog