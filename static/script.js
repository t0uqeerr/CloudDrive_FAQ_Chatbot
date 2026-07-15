const chat = document.getElementById("chat");
const form = document.getElementById("composer");
const input = document.getElementById("input");
const sendBtn = document.getElementById("send");

function addMessage(text, sender) {
  const msg = document.createElement("div");
  msg.className = `msg ${sender}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  msg.appendChild(bubble);
  chat.appendChild(msg);
  chat.scrollTop = chat.scrollHeight;
  return msg;
}

function addMeta(msgEl, matchedQuestion, score) {
  const meta = document.createElement("div");
  meta.className = "meta";
  const pct = Math.round(score * 100);
  meta.innerHTML = `<span class="score-bar"><span class="score-fill" style="width:${pct}%"></span></span>match ${pct}%${matchedQuestion ? " — " + matchedQuestion : ""}`;
  msgEl.appendChild(meta);
}

function showTyping() {
  const msg = document.createElement("div");
  msg.className = "msg bot typing";
  msg.innerHTML = `<div class="bubble"><span class="dot"></span><span class="dot"></span><span class="dot"></span></div>`;
  chat.appendChild(msg);
  chat.scrollTop = chat.scrollHeight;
  return msg;
}

async function sendMessage(text) {
  addMessage(text, "user");
  input.value = "";
  sendBtn.disabled = true;

  const typingEl = showTyping();

  try {
    const res = await fetch("/get_response", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();

    typingEl.remove();
    const botMsg = addMessage(data.answer, "bot");
    addMeta(botMsg, data.matched_question, data.score);
  } catch (err) {
    typingEl.remove();
    addMessage("Something went wrong reaching the server. Is app.py running?", "bot");
  } finally {
    sendBtn.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  sendMessage(text);
});
