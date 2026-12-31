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
import Authors from "./pages/Authors";
import Categories from "./pages/Categories";

import { lazy, Suspense } from "react";

const LibrarianDashboard = lazy(
  () => import("./pages/LibrarianDashboard")
);



function App(){
  return(
    <Layout>
      <Routes>
        <Route path="/" element={<Home />} />

        <Route
            path="/books"
            element={
                <ProtectedRoute>
                    <BookCatalog />
                </ProtectedRoute>
            }
        />

        <Route
            path="/books/:id"
            element={
                <ProtectedRoute>
                    <BookDetails />
                </ProtectedRoute>
            }
        />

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
              <Suspense fallback={<p>Loading dashboard...</p>}>
                <LibrarianDashboard />
              </Suspense>
            </ProtectedRoute>
          }
        />

        <Route
          path="*"
          element={<h1>404 - Page Not Found</h1>}
        />

        <Route 
          path="/authors" 
          element={
            <ProtectedRoute>
              <Authors/>
            </ProtectedRoute>
          }
        />

        <Route
          path="/categories"
          element={
            <ProtectedRoute>
              <Categories/>
            </ProtectedRoute>
          }
        />

      </Routes>
    </Layout>
  );
}

export default App;
