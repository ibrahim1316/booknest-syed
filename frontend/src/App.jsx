import { Routes, Route } from "react-router";

import Layout from "./components/Layout";
import ProtectedRoute from "./components/ProtectedRoute";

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



        <Route path="/my-borrowings" element={
          <ProtectedRoute allowedRoles={["member"]}>
            <MyBorrowings />
          </ProtectedRoute>
        }
         />

        <Route path="/books/new" element={
          <ProtectedRoute allowedRoles={["librarian"]}>
            <AddBook />
          </ProtectedRoute>
        } />
        
        <Route path="/books/:id/edit" element={
          <ProtectedRoute allowedRoles={["librarian"]}>
            <EditBook />
          </ProtectedRoute>
        } />

        <Route
          path="/librarian"
          element={
            <ProtectedRoute allowedRoles={["librarian"]}>
              <LibrarianDashboard />
            </ProtectedRoute>
          }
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
