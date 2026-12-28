
import { useState } from "react";
import { useParams } from "react-router";

function EditBook() {
  const { id } = useParams();

  const [formData, setFormData] = useState({
    title: "Clean Code",
    isbn: "9780132350884",
    total_copies: 10,
    published_year: 2008,
  });

  const [message, setMessage] = useState("");

  function handleChange(event) {
    const { name, value } = event.target;

    setFormData({
      ...formData,
      [name]: value,
    });
  }

  function handleSubmit(event) {
    event.preventDefault();

    if (!formData.title || !formData.isbn) {
      setMessage("Title and ISBN are required.");
      return;
    }

    if (Number(formData.total_copies) < 1) {
      setMessage("Total copies must be at least 1.");
      return;
    }

    setMessage(`Book ${id} updated successfully!`);
  }

  return (
    <div>
      <h1>Edit Book</h1>

      <form onSubmit={handleSubmit}>
        <label>Title</label>
        <input
          name="title"
          value={formData.title}
          onChange={handleChange}
        />

        <label>ISBN</label>
        <input
          name="isbn"
          value={formData.isbn}
          onChange={handleChange}
        />

        <label>Total Copies</label>
        <input
          type="number"
          name="total_copies"
          value={formData.total_copies}
          onChange={handleChange}
        />

        <label>Published Year</label>
        <input
          type="number"
          name="published_year"
          value={formData.published_year}
          onChange={handleChange}
        />

        <button type="submit">Update Book</button>
      </form>

      {message && <p>{message}</p>}
    </div>
  );
}

export default EditBook;
