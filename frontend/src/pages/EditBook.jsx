import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router";
import { apiRequest } from "../services/api";
import BookForm from "../components/BookForm";

function EditBook(){
  const { id } = useParams();
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    tltle: "",
    isbn: "",
    author_id: "",
    category_id: "",
    total_copies: "",
    published_year: ""
});

const [loading, setLoading] = useState(true);
const [saving, setSaving] = useState(false);
const [error, setError] = useState("");

useEffect(() => {
  async function fetchBook(){
    try{
      const book = await apiRequest(`/books/${id}`);

      setFormData({
        title: book.title,
        isbn: book.isbn,
        author_id: book.author_id,
        category_id: book.category_id,
        total_copies: book.total_copies,
        published_year: book.published_year ?? ""
      });
    } catch(err){
      setError(err.message);
    } finally{
      setLoading(false);
    }
  }

  fetchBook();

},[id]);

function handleChange(event){
  const {name,value} = event.target;

  setFormData(prev => ({
    ...prev,
    [name]: value
  }));
}

async function handleSubmit(event){
  event.preventDefault();

  setSaving(true);
  setError("");

  const bookData = {
    ...formData,
    author_id: Number(formData.author_id),
    category_id: Number(formData.category_id),
    total_copies: Number(formData.total_copies),
    published_year: formData.published_year ? Number(formData.published_year) : null
  };

  try{
    await apiRequest(`/books/${id}`,"PATCH",bookData);
    navigate("/books");
  } catch (err) {
    setError(err.message);
  } finally {
    setSaving(false);
  }
}

if (loading) return <p>Loading book...</p>;

return (
  <section>
    <h1>Edit Book</h1>

    {error && <p>{error}</p>}

    <BookForm
    formData={formData}
    onChange={handleChange}
    onSubmit={handleSubmit}
    submitLabel="Update Book"
    loading={saving}
    />
  </section>
);
} 

export default EditBook;