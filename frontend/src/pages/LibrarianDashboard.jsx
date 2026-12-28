
import { Link } from "react-router";

function LibrarianDashboard() {
  const stats = {
    total_books: 120,
    total_members: 45,
    active_borrowings: 28,
  };

  return (
    <div>
      <h1>Librarian Dashboard</h1>

      <div className="dashboard-stats">
        <div>
          <h3>Total Books</h3>
          <p>{stats.total_books}</p>
        </div>

        <div>
          <h3>Total Members</h3>
          <p>{stats.total_members}</p>
        </div>

        <div>
          <h3>Active Borrowings</h3>
          <p>{stats.active_borrowings}</p>
        </div>
      </div>

      <div>
        <h2>Quick Actions</h2>

        <Link to="/books/new">Add New Book</Link>
        <br />
        <Link to="/books">View Book Catalog</Link>
      </div>
    </div>
  );
}

export default LibrarianDashboard;
