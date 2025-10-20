<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <title>Chatbot Assistant</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <style>
    body {
      font-family: "Segoe UI", sans-serif;
      background: #f4f4f9;
      margin: 0;
      display: flex;
      flex-direction: column;
      height: 100vh;
    }
    #chat-container {
      flex: 1;
      display: flex;
      flex-direction: column;
      padding: 10px;
      overflow-y: auto;
    }
    .message {
      max-width: 80%;
      padding: 10px 15px;
      border-radius: 12px;
      margin-bottom: 10px;
      line-height: 1.4;
    }
    .user {
      align-self: flex-end;
      background: #0078d7;
      color: white;
    }
    .bot {
      align-self: flex-start;
      background: #e2e2e2;
    }
    #input-container {
      display: flex;
      padding: 10px;
      border-top: 1px solid #ddd;
      background: white;
    }
    #user-input {
      flex: 1;
      padding: 10px;
      font-size: 16px;
      border: 1px solid #ccc;
      border-radius: 6px;
    }
    button {
      margin-left: 8px;
      padding: 10px 15px;
      font-size: 16px;
      background: #0078d7;
      color: white;
      border: none;
      border-radius: 6px;
      cursor: pointer;
    }
    button:hover {
      background: #005fa3;
    }
  </style>
</head>
<body>
  <div id="chat-container"></div>

  <div id="input-container">
    <input type="text" id="user-input" placeholder="พิมพ์คำถามของคุณ..." />
    <button onclick="sendMessage()">ส่ง</button>
  </div>

  <script>
    const API_URL = "http://127.0.0.1:8000/chat";
    const chatContainer = document.getElementById("chat-container");
    const input = document.getElementById("user-input");

    function addMessage(text, sender) {
      const msg = document.createElement("div");
      msg.classList.add("message", sender);
      msg.textContent = text;
      chatContainer.appendChild(msg);
      chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    async function sendMessage() {
      const question = input.value.trim();
      if (!question) return;

      addMessage(question, "user");
      input.value = "";

      addMessage("⏳ กำลังประมวลผล...", "bot");

      try {
        const res = await fetch(API_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question }),
        });
        const data = await res.json();

        // ลบข้อความ "กำลังประมวลผล..."
        chatContainer.removeChild(chatContainer.lastChild);

        addMessage(data.answer || "ขออภัย ระบบไม่สามารถตอบคำถามได้", "bot");
      } catch (err) {
        console.error(err);
        addMessage("เกิดข้อผิดพลาดในการเชื่อมต่อเซิร์ฟเวอร์", "bot");
      }
    }

    // กด Enter เพื่อส่งข้อความ
    input.addEventListener("keypress", (e) => {
      if (e.key === "Enter") sendMessage();
    });
  </script>
</body>
</html>
