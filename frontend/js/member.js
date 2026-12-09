document.addEventListener("DOMContentLoaded", async () => {
  document.getElementById("logout-button")?.addEventListener("click", () => {
    sessionStorage.removeItem("bookie_token");
    sessionStorage.removeItem("bookie_member_id");
    window.location.href = "index.html";
  });
  const message = document.getElementById("member-message");
  try {
    const member = await window.apiRequest(window.API_ROUTES.member);
    document.getElementById("member-name").textContent = `${member.firstname || ""} ${member.lastname || ""}`.trim() || "Bookie member";
    document.getElementById("member-email").textContent = member.email || "";
    const reading = member.currently_reading;
    document.getElementById("currently-reading").textContent = reading
      ? (typeof reading === "string" ? reading : `${reading.book_name || "Book"}${reading.book_author ? " — " + reading.book_author : ""}`)
      : "Nothing checked out right now";
    document.getElementById("rental-count").textContent = member.active_rentals_count ?? "—";
  } catch (error) { message.textContent = error.message; }
});
