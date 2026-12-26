export default class ApiService {
    #token;
    constructor(token = null) { this.#token = token; }
    get token() { return this.#token; }
    set token(value) { this.#token = value; }

    async #request(method, uri, body, authenticated = true) {
        const headers = { Accept: "application/json" };
        if (body !== undefined) headers["Content-Type"] = "application/json";
        if (authenticated && this.#token) headers.Authorization = "Bearer " + this.#token;
        let response, result;
        try {
            const url = "/api/v1" + "/" + uri.replace(/^\/+/, "");
            response = await fetch(url, { method, headers, body: JSON.stringify(body) });
            const raw = await response.text();
            result = raw.trim() ? JSON.parse(raw) : null;
            if (response.ok && result && result.success !== false) return result;
            if (response.ok && !raw.trim() && method === "DELETE") return { success: true };
        } catch {
            result = null;
        }
        const message = result?.error?.details?.message || result?.error?.message ||
            result?.message || (response ? "Resposta inválida do servidor (HTTP " + response.status + ")."
                                         : "Não foi possível conectar ao servidor.");
        if (method === "DELETE") throw new Error(message);
        return { success: false, message, error: { message } };
    }

    simpleGet(uri) { return this.#request("GET", uri, undefined, false); }
    get(uri) { return this.#request("GET", uri); }
    getById(uri, id) { return this.get(uri + "/" + encodeURIComponent(id)); }
    post(uri, data) { return this.#request("POST", uri, data); }
    put(uri, id, data) { return this.#request("PUT", uri + "/" + encodeURIComponent(id), data); }
    delete(uri, id) { return this.#request("DELETE", uri + "/" + encodeURIComponent(id)); }
}
