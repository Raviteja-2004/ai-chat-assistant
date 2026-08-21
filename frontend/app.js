const API_URL = window.API_BASE_URL || "http://localhost:8000/chat";

const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messagesEl = document.getElementById("messages");
const errorEl = document.getElementById("error");

let conversationId = null;

function addMessage(text, role) {
  const div = document.createElement("div");
  div.className = `message ${role}`;
  div.textContent = text;
  messagesEl.appendChild(div);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return div;
}

function showError(message) {
  errorEl.textContent = message;
  errorEl.classList.remove("hidden");
}

function clearError() {
  errorEl.classList.add("hidden");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) return;

  clearError();
  addMessage(text, "user");
  input.value = "";

  const loadingEl = addMessage("Thinking...", "loading");
  const button = form.querySelector("button");
  button.disabled = true;

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text, conversation_id: conversationId }),
    });

    const data = await response.json();
    loadingEl.remove();

    if (!response.ok) {
      showError(data.detail || data.error || "Something went wrong.");
      return;
    }

    conversationId = data.conversation_id;
    addMessage(data.response, "assistant");
  } catch (err) {
    loadingEl.remove();
    showError("Could not reach the server. Is it running?");
  } finally {
    button.disabled = false;
  }
});
