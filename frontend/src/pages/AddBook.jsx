import { useState } from "react";
import { useNavigate } from "react-router";
import { apiRequest } from "../services/api";
import BookForm from "../components/BookForm";

function AddBook(){
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    title: "",
    isbn: "",
    author_id: "",
    category_id: "",
    total_copies: "",
    published_year: ""
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function handleChange(event){
    const {name,value} = event.target;

    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  }

  async function handleSubmit(event){
    event.preventDefault();

    setLoading(true);
    setError("");

    const booksData = {
      ...formData,
      author_id: Number(formData.author_id),
      category_id: Number(formData.category_id),
      total_copies: Number(formData.total_copies),
      published_year: formData.published_year ? Number(formData.published_year) : null
    };

    try{
      await apiRequest("/books/", "POST", booksData);
      navigate("/books");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section>
      <h1>Add Book</h1>

      {error && <p>{error}</p>}

      <BookForm
        formData={formData}
        onChange={handleChange}
        onSubmit={handleSubmit}
        submitLabel="Add Book"
        loading={loading}
      />
    </section>
  )
}

export default AddBook;
