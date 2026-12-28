import { Routes, Route } from "react-router";

import Layout from "./components/Layout";

import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import BookCatalog from "./pages/BookCatalog";
import BookDetails from "./pages/BookDetails";
import AddBook from "./pages/AddBook";
import EditBook from "./pages/EditBook";
import MyBorrowings from "./pages/MyBorrowings";
import LibrarianDashboard from "./pages/LibrarianDashboard";


function App(){
  return(
    <Layout>
      <Routes>
        <Route path="/" element={<Home />} />

        <Route path="/books" element={<BookCatalog />} />
        <Route path="/books/:id" element={<BookDetails />} />

        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />

        <Route path="/books/new" element={<AddBook />} />
        <Route path="/books/:id/edit" element={<EditBook />} />

        <Route path="/my-borrowings" element={<MyBorrowings />} />

        <Route
          path="/librarian"
          element={<LibrarianDashboard />}
        />

        <Route
          path="*"
          element={<h1>404 - Page Not Found</h1>}
        />
      </Routes>
    </Layout>
  );
}

export default App;
