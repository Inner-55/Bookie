document.addEventListener("DOMContentLoaded", () => {
  const loginPanel = document.getElementById("login-panel");
  const otpPanel = document.getElementById("otp-panel");
  const loginForm = document.getElementById("login-form");
  const otpForm = document.getElementById("otp-form");

  if (!loginPanel || !otpPanel || !loginForm || !otpForm) return;

  let challengeId = null;
  let accountEmail = "";

  loginForm.addEventListener("submit", async event => {
    event.preventDefault();
    const email = document.getElementById("login-email").value.trim();
    const password = document.getElementById("login-password").value;
    const message = document.getElementById("login-message");
    const button = loginForm.querySelector("button");
    message.textContent = "";
    button.disabled = true;
    button.querySelector(".button-label").textContent = "Signing in...";

    try {
      const data = await window.apiRequest(window.API_ROUTES.login, {
        method: "POST",
        body: JSON.stringify({ email, password })
      });
      challengeId = data.challenge_id;
      if (!challengeId) throw new Error("Login API did not return challenge_id.");
      accountEmail = email;
      document.getElementById("otp-email").textContent = email;
      document.getElementById("login-otp").value = "";
      document.getElementById("otp-message").textContent = "";
      loginPanel.hidden = true;
      otpPanel.hidden = false;
      document.getElementById("login-otp").focus();
    } catch (error) {
      message.textContent = error.message;
    } finally {
      button.disabled = false;
      button.querySelector(".button-label").textContent = "Sign in";
    }
  });

  otpForm.addEventListener("submit", async event => {
    event.preventDefault();
    const otp = document.getElementById("login-otp").value.trim();
    const message = document.getElementById("otp-message");
    const button = otpForm.querySelector("button");
    if (!challengeId) {
      message.textContent = "Your login verification has expired. Please sign in again.";
      return;
    }
    if (!/^\d{6}$/.test(otp)) {
      message.textContent = "Enter the six-digit code from your email.";
      return;
    }
    button.disabled = true;
    button.querySelector(".button-label").textContent = "Verifying...";
    message.textContent = "";
    try {
      const data = await window.apiRequest(window.API_ROUTES.verifyLoginOtp, {
        method: "POST",
        body: JSON.stringify({ challenge_id: challengeId, otp })
      });
      if (!data.access_token) throw new Error("OTP was accepted but the API did not return access_token.");
      sessionStorage.setItem("bookie_token", data.access_token);
      if (data.member_id != null) sessionStorage.setItem("bookie_member_id", String(data.member_id));
      window.location.href = "books.html";
    } catch (error) {
      message.textContent = error.message;
    } finally {
      button.disabled = false;
      button.querySelector(".button-label").textContent = "Verify code";
    }
  });

  document.getElementById("back-to-login").addEventListener("click", () => {
    challengeId = null;
    otpPanel.hidden = true;
    loginPanel.hidden = false;
    document.getElementById("login-otp").value = "";
    document.getElementById("otp-message").textContent = "";
  });
});
