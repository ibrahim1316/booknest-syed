import { useState } from "react";
import { useNavigate, useLocation } from "react-router";
import { useAuth } from "../context/AuthContext";

function Login() {

    const navigate = useNavigate();
    const location = useLocation();
    const { login } = useAuth();

    const [formData, setFormData] = useState({
        email: "",
        password: ""
    });

    const [errors, setErrors] = useState({});
    const [message, setMessage] = useState(location.state?.message || "");
    const [loading, setLoading] = useState(false);


    function handleChange(e){
        const {name, value} = e.target;

        setFormData({
            ...formData,[name]: value
        });
    }

    async function handleSubmit(e){
        e.preventDefault();

        const newErrors = {};

        if(!formData.email.trim()){
            newErrors.email = "Email is required";
        }

        if (!formData.password.trim()) {
            newErrors.password = "Password is required";
        }

        setErrors(newErrors);
        setMessage("");

        if(Object.keys(newErrors).length > 0){
            return;
        }

        try{
            setLoading(true);

            await login(formData.email, formData.password);

            setMessage("Login successful!");
            navigate("/");
        } catch (error) {
            setMessage(error.message);
        } finally {
            setLoading(false);
        }

    }

    return(
        <section>
            <h1>Login</h1>
            
            <form onSubmit={handleSubmit}>
                <div>
                    <label>Email</label>
                    <input 
                        type="email" 
                        name="email" 
                        value={formData.email} 
                        onChange={handleChange}
                    />
                    <p>{errors.email}</p>
                </div>

                <div>
                    <label>Password</label>
                    <input
                        type="password"
                        name="password"
                        value={formData.password}
                        onChange={handleChange}
                    />
                    <p>{errors.password}</p>
                </div>
                <button type="submit" disabled={loading}>{loading ? "Logging in..." : "Login"}</button>
            </form>

            <p>{message}</p>
        </section>
    );
}

export default Login

