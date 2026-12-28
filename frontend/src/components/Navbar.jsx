import { NavLink } from "react-router"

function Navbar(){
    return (
        <nav className="navbar">
            <div className="nav-brand">
                <NavLink to="/">BookNest</NavLink>
            </div>

            <div className="nav-links">
                <NavLink to="/">Home</NavLink>
                <NavLink to="/books">Books</NavLink>
                <NavLink to="/my-borrowings">My Borrowings</NavLink>
                <NavLink to="/librarian">Librarian</NavLink>
                <NavLink to="/login">Login</NavLink>
                <NavLink to="/register">Register</NavLink>
            </div>

        </nav>
    );
}

export default Navbar;

