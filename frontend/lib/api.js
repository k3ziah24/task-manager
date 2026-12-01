const API_URL = process.env.NEXT_PUBLIC_API_URL;

async function request(path, options = {}) {
    // fetch(url, options) sends a HTTP request with headers
    const res = await fetch(`${API_URL}${path}`,
        { headers: { "Content-Type": "application/json"},
        ...options, });
    
    
    if (!res.ok) {
        let message = `Request failed (${res.status})`;
        try {
            const data = await res.json();
            if (typeof data.detail === "string") message = data.detail;
        } catch {}
        throw new Error(message);
        }
    // if success but no bodYy (DELETE )
    if (res.status === 204) return null;

    // otherwise return JSON text in response
    return res.json();

    }

    export function getTasks() {
        return request("/tasks");
    }

    // create a task
    // only need to pass in title & description, postgres initiates id etc..
    export function createTask(title, description) {
        return request("/tasks", {
            method: "POST",
            //stringify to convert js object > json text
            body: JSON.stringify({ title, description }),
        });
    }

    //edit 'completed' field to add toggle completed/not functionality
    export function setCompleted(id, completed) {
        return request(`/tasks/${id}`, {
            method: "PATCH",
            body: JSON.stringify({completed}),
        });
    }


