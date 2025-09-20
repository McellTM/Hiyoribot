const chat = document.getElementById("chat");
const text = document.getElementById("text");
const send = document.getElementById("send");

function addMsg(role, content) {
  const div = document.createElement("div");
  div.className = `msg ${role === "user" ? "user" : "bot"}`;
  div.textContent = content; // avoid innerHTML to prevent XSS
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

send.onclick = async () => {
  const message = text.value.trim();
  if (!message) return;
  addMsg("user", message);
  text.value = "";
  try {
    const r = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const j = await r.json();
    addMsg("bot", j.reply);
  } catch (e) {
    addMsg("bot", "(network error) I couldn't reach the server.");
  }
};

// Allow Enter key to send
text.addEventListener("keydown", (e) => {
  if (e.key === "Enter") send.click();
});
