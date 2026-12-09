document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("signup-form");
  if (!form) return;
  form.addEventListener("submit", async event => {
    event.preventDefault();
    const message = document.getElementById("signup-message");
    const button = form.querySelector("button");
    const payload = {
      firstname: document.getElementById("firstname").value.trim(),
      lastname: document.getElementById("lastname").value.trim(),
      email: document.getElementById("signup-email").value.trim(),
      password: document.getElementById("signup-password").value
    };
    button.disabled = true;
    message.textContent = "Creating your account...";
    try {
      const data = await window.apiRequest(window.API_ROUTES.signup, {
        method: "POST", body: JSON.stringify(payload)
      });
      message.textContent = data.message || "Account created. You can now sign in.";
      form.reset();
    } catch (error) {
      message.textContent = error.message;
    } finally {
      button.disabled = false;
    }
  });
});
