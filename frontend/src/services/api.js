const API_URL = "http://127.0.0.1:8000/api/v1/auth";

function parseErrorMessage(data) {
    if (!data || typeof data !== "object") return null;
    if (typeof data.detail === "string") return data.detail;
    if (Array.isArray(data.detail)) {
        return data.detail.map((e) => e.msg ?? JSON.stringify(e)).join(" ");
    }
    if (data.error) return data.error;
    if (data.message) return data.message;
    return null;
}

async function readJsonSafe(response) {
    try {
        return await response.json();
    } catch {
        return {};
    }
}

/** El backend devuelve `acces_token` (typo); normalizamos a `access_token`. */
function normalizeLoginPayload(data) {
    const token = data.access_token ?? data.acces_token;
    if (!token) return data;
    return { ...data, access_token: token };
}

export function getStoredUser() {
    try {
        const raw = localStorage.getItem("user");
        if (!raw || raw === "undefined") return null;
        return JSON.parse(raw);
    } catch {
        return null;
    }
}

export const registerUser = async (userData) => {
    const payload = {
        name: userData.name,
        middle_name: userData.middle_name ?? "",
        last_name: userData.last_name ?? "",
        tag: userData.tag,
        password: userData.password,
        experience: userData.experience ?? 0,
        levels_completed: userData.levels_completed ?? 0,
    };

    const response = await fetch(`${API_URL}/register`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
    });

    const data = await readJsonSafe(response);

    if (!response.ok) {
        throw new Error(parseErrorMessage(data) || "Error al registrar usuario");
    }

    return data;
};

export const loginUser = async (userData) => {
    const response = await fetch(`${API_URL}/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(userData),
    });

    const data = await readJsonSafe(response);

    // El servicio puede responder 200 con { error: "..." } en fallos de login
    if (data.error) {
        throw new Error(data.error);
    }

    if (!response.ok) {
        throw new Error(parseErrorMessage(data) || "Error al iniciar sesión");
    }

    const normalized = normalizeLoginPayload(data);
    if (!normalized.access_token) {
        throw new Error("No se recibió token de acceso");
    }

    return normalized;
};