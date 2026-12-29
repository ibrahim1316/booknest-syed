import {createContext, useContext, useState, useEffect} from "react";
import { apiRequest } from "../services/api";

const AuthContext = createContext();

export function AuthProvider({children}){

    const [user, setUser] = useState(null);
    const [token, setToken] = useState(
        localStorage.getItem("access_token")
    );
    const [isLoading, setIsLoading] = useState(true);

    useEffect(() => {
        const restoreUser = async () => {

            const savedToken = localStorage.getItem("access_token");

            if(!savedToken){
                setIsLoading(false);
                return;
            }

            try{
                const currentUser =await apiRequest("/auth/me");

                setToken(savedToken);
                setUser(currentUser);
            } catch (error) {
                localStorage.removeItem("access_token");

                setToken(null);
                setUser(null);
            } finally {
                setIsLoading(false);
            }
        };

        restoreUser();
    }, []);

    const login = async (email, password) => {

        const data  = await apiRequest("/auth/login","POST",{
            email, password
        });

        localStorage.setItem("access_token", data.access_token);
        setToken(data.access_token);
        try{
        const currentUser =await apiRequest("/auth/me");

        setUser(currentUser);

        return currentUser;
        }catch (error) {
            localStorage.removeItem("access_token");
            setToken(null);
            setUser(null);
            throw error;
        }
    };

    const logout = () => {
        localStorage.removeItem("access_token");
        setToken(null);
        setUser(null);
    };

    return (
        <AuthContext.Provider value={{
            user,
            token,
            isLoading,
            isAuthenticated: !!user,
            login,
            logout}}>
            {children}
        </AuthContext.Provider>
    );
} 

export function useAuth() {
    return useContext(AuthContext);
}

