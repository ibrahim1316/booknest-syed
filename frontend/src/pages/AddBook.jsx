
import { useState } from "react";

function AddBook() {
  const [formData, setFormData] = useState({
    title: "",
    isbn: "",
    author_id: "",
    category_id: "",
    total_copies: "",
    published_year: ""
  });

  const [errors, setErrors] = useState({});
  const [message, setMessage] = useState("");

  function handleChange(e) {
    const { name, value } = e.target;

    setFormData({
      ...formData,
      [name]: value
    });
  }

  function handleSubmit(e) {
    e.preventDefault();
    const newErrors = {};

    if (!formData.title.trim()) {
      newErrors.title = "Title is required";
    }

    if (!formData.isbn.trim()) {
      newErrors.isbn = "ISBN is required";
    }

    if (!formData.author_id) {
      newErrors.author_id = "Author ID is required";
    }

    if (!formData.category_id) {
      newErrors.category_id = "Category ID is required";
    }

    if (!formData.total_copies || Number(formData.total_copies) < 1) {
      newErrors.total_copies = "Enter at least one copy";
    }

    if (
      formData.published_year &&
      (Number(formData.published_year) < 1 ||
       Number(formData.published_year) > new Date().getFullYear())
    ) {
      newErrors.published_year = "Enter a valid published year";
    }

    setErrors(newErrors);

    if (Object.keys(newErrors).length === 0) {
      setMessage("Book details validated successfully!");
    } else {
      setMessage("");
    }
  }

  return (
    <section>
      <h1>Add Book</h1>

      <form onSubmit={handleSubmit}>
        <div>
          <label>Title</label>
          <input
            name="title"
            value={formData.title}
            onChange={handleChange}
          />
          <p>{errors.title}</p>
        </div>

        <div>
          <label>ISBN</label>
          <input
            name="isbn"
            value={formData.isbn}
            onChange={handleChange}
          />
          <p>{errors.isbn}</p>
        </div>

        <div>
          <label>Author ID</label>
          <input
            type="number"
            name="author_id"
            value={formData.author_id}
            onChange={handleChange}
          />
          <p>{errors.author_id}</p>
        </div>

        <div>
          <label>Category ID</label>
          <input
            type="number"
            name="category_id"
            value={formData.category_id}
            onChange={handleChange}
          />
          <p>{errors.category_id}</p>
        </div>

        <div>
          <label>Total Copies</label>
          <input
            type="number"
            name="total_copies"
            value={formData.total_copies}
            onChange={handleChange}
          />
          <p>{errors.total_copies}</p>
        </div>

        <div>
          <label>Published Year</label>
          <input
            type="number"
            name="published_year"
            value={formData.published_year}
            onChange={handleChange}
          />
          <p>{errors.published_year}</p>
        </div>

        <button type="submit">Add Book</button>
      </form>

      <p>{message}</p>
    </section>
  );
}

export default AddBook;
