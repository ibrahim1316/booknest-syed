import { NavLink, useNavigate } from "react-router"
import { useAuth } from "../context/AuthContext";

function Navbar(){

    const {user,logout} = useAuth();
    const navigate = useNavigate();

    function handleLogout() {
        logout();
        navigate("/login");
    }

    return (
        <nav className="navbar">
            <div className="nav-brand">
                <NavLink to="/">BookNest</NavLink>
            </div>

            <div className="nav-links">
                <NavLink to="/">Home</NavLink>
                <NavLink to="/books">Books</NavLink>

                {user ? (
                    <>
                        {user.role === "member" && (
                            <NavLink to="/my-borrowings">My Borrowings</NavLink>
                        )}

                        {user.role === "librarian" && (

                            <>
                                <NavLink to="/books/new">Add Book</NavLink>
                                <NavLink to="/librarian">Librarian Dashboard</NavLink>
                            </>
                        )}

                        <span>Welcome, {user.name}</span>

                        <button onClick={handleLogout}>Logout</button>
                    </>
                ) : (
                    <>
                        <NavLink to="/login">Login</NavLink>
                        <NavLink to="/register">Register</NavLink>
                    </>
                )}

         
            </div>

        </nav>
    );
}

export default Navbar;

