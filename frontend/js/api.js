// Shared Bookie API helper. The FastAPI server must be running on port 8000.
window.API_BASE_URL = "http://127.0.0.1:8000";
window.API_ROUTES = {
  login: "/login",
  verifyLoginOtp: "/verify-login-otp",
  signup: "/signup",
  books: "/books",
  addBook: "/books",
  member: "/members/me"
};

window.apiRequest = async function(path, options = {}) {
  const token = sessionStorage.getItem("bookie_token");
  const headers = {
    "Content-Type": "application/json",
    ...(token ? { "Authorization": `Bearer ${token}` } : {}),
    ...(options.headers || {})
  };

  let response;
  try {
    response = await fetch(`${window.API_BASE_URL}${path}`, {
      ...options,
      headers
    });
  } catch (error) {
    throw new Error("Cannot reach Bookie API. Make sure FastAPI is running at http://127.0.0.1:8000 and allows this frontend origin.");
  }

  const type = response.headers.get("content-type") || "";
  const data = type.includes("application/json") ? await response.json() : await response.text();

  if (!response.ok) {
    const detail = typeof data === "string" ? data : (data.detail || data.message);
    throw new Error(detail || `Request failed (${response.status}).`);
  }
  return data;
};
