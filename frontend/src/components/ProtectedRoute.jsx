import { Navigate, useLocation } from "react-router";
import { useAuth } from "../context/AuthContext";

function ProtectedRoute({ children, allowedRoles }){

    const { user, isLoading } = useAuth();
    const location = useLocation();

    if (isLoading) {
        return <p>Checking authentication...</p>
    }

    if(!user){
        return(
            <Navigate 
            to="/login"
            replace
            state={{from : location}}
            />
        );
    }

    if (allowedRoles && !allowedRoles.includes(user.role)){
        return (
            <div>
                <h2>403 - Access Denied</h2>
                <p>You are not authorized to access this page.</p>
            </div>
        );
    }

    return children;
}

export default ProtectedRoute;