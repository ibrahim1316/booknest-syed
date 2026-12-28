import { useState } from "react";
function Login() {

    const [formData, setFormData] = useState({
        email: "",
        password: ""
    });

    const [errors, setErrors] = useState({});
    const [message, setMessage] = useState("");

    function handleChange(e){
        const {name, value} = e.target;

        setFormData({
            ...formData,[name]: value
        });
    }

    function handleSubmit(e){
        e.preventDefault();
        const newErrors = {};

        if(!formData.email.trim()){
            newErrors.email = "Email is required";
        }

        if (!formData.password.trim()) {
            newErrors.password = "Password is required";
        }

        setErrors(newErrors);

        if(Object.keys(newErrors).length === 0){
            setMessage("Login form submitted successfully!");
        }else{
            setMessage("");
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
                <button type="submit">Login</button>
            </form>

            <p>{message}</p>
        </section>
    );
}

export default Login

