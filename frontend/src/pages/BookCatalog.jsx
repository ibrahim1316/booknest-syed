import BookCard from "../components/BookCard";
import { useEffect, useState, useMemo } from "react";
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

  const [searchInput, setSearchInput] = useState("");
  const [debouncedSearch, setDebouncedSearch] = useState("");

  const [categoryId, setCategoryId] = useState("");
  const [availableOnly, setAvailableOnly] = useState(false);
  const [sortBy, setSortBy] = useState("newest");
  const [categories, setCategories] = useState([]);

  const totalAvailableCopies = useMemo(() => {
    return books.reduce(
      (total, book) => total+book.available_copies, 0
    );
  },[books])

  async function fetchBooks(){
    try{
      setLoading(true);
      setError(null);

      const query = new URLSearchParams({
          page: String(page),
          size: String(size),
          sort_by: sortBy,
          available_only: String(availableOnly)
      });

      if (debouncedSearch.trim()) {
          query.set("search", debouncedSearch.trim());
      }

      if (categoryId){
          query.set("category_id",categoryId);
      }

      const data = await apiRequest(`/books/?${query.toString()}`);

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
  }, [page, size, debouncedSearch, categoryId, availableOnly, sortBy]);


  useEffect(()=>{
    const timer = setTimeout(() => {
      setDebouncedSearch(searchInput);
      setPage(1);
    },300);
    return () => clearTimeout(timer);
  },[searchInput]);

  useEffect(() => {
    async function fetchCategories() {
        try {
            const data = await apiRequest("/categories/");
            setCategories(data);
        } catch (err) {
            setError(err.message);
        }
    }

    fetchCategories();
}, []);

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
      <div className="book-filters">
        <input
              type="text"
              placeholder="Search books by title or author..."
              value={searchInput}
              onChange={(e) => setSearchInput(e.target.value)}
          />
          <select
              value={categoryId}
              onChange={(e) => {
                  setCategoryId(e.target.value);
                  setPage(1);
              }}
          >
              <option value="">All Categories</option>

              {categories.map(category => (
                  <option key={category.id} value={category.id}>
                      {category.name}
                  </option>
              ))}
          </select>

          <label>
            <input
                  type="checkbox"
                  checked={availableOnly}
                  onChange={(e) => {
                      setAvailableOnly(e.target.checked);
                      setPage(1);
                  }}
              />
              Available books only
          </label>

          <select
              value={sortBy}
              onChange={(e) => {
                  setSortBy(e.target.value);
                  setPage(1);
              }}
          >
              <option value="newest">Newest First</option>
              <option value="title">Title A-Z</option>
          </select>
      </div>

      {books.length === 0 ? (
        <p>No books available.</p>

      ) : (


        <div className="book-list">
          {/* <p>
              Available copies on this page: {totalAvailableCopies}
          </p> */}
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