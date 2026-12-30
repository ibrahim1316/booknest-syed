import FormField from "./FormField";

function BookForm({formData, onChange, onSubmit, submitLabel, loading}){
    return (
        <form onSubmit={onSubmit}>
            <FormField
                label="Title"
                name="title"
                value={formData.title}
                onChange={onChange}
                required
                />

                <FormField
                label="ISBN"
                name="isbn"
                value={formData.isbn}
                onChange={onChange}
                required
                />

                <FormField
                label="Author ID"
                name="author_id"
                type="number"
                value={formData.author_id}
                onChange={onChange}
                required
                />

                <FormField
                label="Category ID"
                name="category_id"
                type="number"
                value={formData.category_id}
                onChange={onChange}
                required
                />

                <FormField
                label="Total Copies"
                name="total_copies"
                type="number"
                value={formData.total_copies}
                onChange={onChange}
                required
                />

                <FormField
                label="Published Year"
                name="published_year"
                type="number"
                value={formData.published_year}
                onChange={onChange}
                />

            <button type="submit" disabled={loading}>
                {loading ? "Please wait..." : submitLabel}
            </button>


        </form>
    );
}

export default BookForm;
