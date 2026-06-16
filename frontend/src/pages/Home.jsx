import { useNavigate } from "react-router-dom";
import { getStoredUser } from "../services/api";

export default function Home() {
    const navigate = useNavigate();
    const user = getStoredUser();

    const handleLogout = () => {
        localStorage.removeItem("token");
        localStorage.removeItem("user");
        navigate("/");
    };

    return (
        <div>
            <h1>Home</h1>

            

            {user ? (
                <>
                    <p>{user.tag}</p>
                    <p>{user.experience}</p>
                    <p>{user.levels_completed}</p>
                    <h1>Hola, {user.name}</h1>
                </>
            ) : (
                <p>Inicia sesión de nuevo para ver tu perfil.</p>
            )}

            <button onClick={handleLogout}>Logout</button>
        </div>
    );
}   
