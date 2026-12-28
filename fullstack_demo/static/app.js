"use strict";

const form = document.querySelector("#message-form");
const input = document.querySelector("#message-input");
const messages = document.querySelector("#messages");
const sendButton = document.querySelector("#send-button");
const errorText = document.querySelector("#error-text");
const statusDot = document.querySelector("#service-status");
const statusText = document.querySelector("#status-text");
const newConversationButton = document.querySelector("#new-conversation");

let conversationId = null;

function setServiceStatus(isOnline, text) {
  statusDot.classList.toggle("ok", isOnline);
  statusDot.classList.toggle("error", !isOnline);
  statusText.textContent = text;
}

function addMessage(role, body) {
  messages.querySelector(".empty-state")?.remove();
  const item = document.createElement("p");
  item.className = `message ${role}`;
  item.textContent = body;
  messages.append(item);
  messages.scrollTop = messages.scrollHeight;
}

async function readError(response) {
  try {
    const payload = await response.json();
    const detail = payload.detail;
    if (Array.isArray(detail)) {
      return detail.map((issue) => issue.msg).join("；");
    }
    return typeof detail === "string" ? detail : `请求失败 (${response.status})`;
  } catch {
    return `请求失败 (${response.status})`;
  }
}

async function checkHealth() {
  try {
    const response = await fetch("/api/health");
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    setServiceStatus(true, "后端已连接");
  } catch {
    setServiceStatus(false, "后端暂不可用，请确认本地服务已启动");
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) {
    errorText.textContent = "请输入问题。";
    input.focus();
    return;
  }

  errorText.textContent = "";
  sendButton.disabled = true;
  try {
    const response = await fetch("/api/messages", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message,
        ...(conversationId === null ? {} : { conversation_id: conversationId }),
      }),
    });
    if (!response.ok) {
      throw new Error(await readError(response));
    }

    const result = await response.json();
    conversationId = result.conversation_id;
    addMessage("user", result.user_message.body);
    addMessage("assistant", result.assistant_message.body);
    input.value = "";
    input.focus();
  } catch (error) {
    errorText.textContent = error instanceof Error ? error.message : "请求失败，请稍后重试。";
  } finally {
    sendButton.disabled = false;
  }
});

newConversationButton.addEventListener("click", () => {
  conversationId = null;
  messages.replaceChildren();
  const emptyState = document.createElement("p");
  emptyState.className = "empty-state";
  emptyState.textContent = "新会话已开始。试试询问“退货政策”或“运费”。";
  messages.append(emptyState);
  errorText.textContent = "";
  input.focus();
});

checkHealth();
