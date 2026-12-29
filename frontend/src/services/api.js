const BASE_URL = import.meta.env.VITE_API_URL;

export async function apiRequest(endpoint, method = "GET", body = null){
    try{
        const headers = {};

        if (body !== null ){
            headers["Content-Type"] = "application/json";
        }

        const token = localStorage.getItem("access_token");

        if (token) {
            headers["Authorization"] = `Bearer ${token}`;
        }

        const response = await fetch(`${BASE_URL}${endpoint}`,{
            method,headers,body: body !== null ? JSON.stringify(body) : null
        });

        if(!response.ok){
            let message = "Something went wrong";

            try{
                const errorData = await response.json();
                message = errorData.detail || message;
            } catch {

            }

            throw new Error(message);
        }

        if (response.status === 204){
            return null;
        }

        return await response.json();
    } catch (error){
        console.error("API Error:",error.message);
        throw error;
    }
}