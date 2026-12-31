import { useEffect, useState } from "react";
import { useParams } from "react-router";
import { apiRequest } from "../services/api";

function BookDetails() {
  const { id } = useParams();

  const [book, setBook] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(()=>{
    async function fetchBook(){
      try{
        setLoading(true);
        setError("");

        const data = await apiRequest(`/books/${id}`);
        setBook(data);
      } catch (err){
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchBook();
  },[id]);

  if (loading) return <p>Loading book details...</p>;
  if (error) return <p className="error-message">{error}</p>;
  if (!book) return <h2>Book not found.</h2>;


  return (
    <div className="book-details">
      <h1>{book.title}</h1>
      <p>ISBN: {book.isbn}</p>
      <p>Author: {book.author?.name ?? book.author_id}</p>
      <p>Category: {book.category?.name ?? book.category_id}</p>
      <p>Published Year: {book.published_year}</p>
      <p>Total Copies: {book.total_copies}</p>
      <p>Available Copies: {book.available_copies} </p>
    </div>
  );
}

export default BookDetails;
