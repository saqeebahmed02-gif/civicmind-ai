import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("");

  const askAI = async () => {
    if (!message) return;

    try {
      const res = await axios.post("http://127.0.0.1:5000/chat", {
        message: message,
      });

      setReply(res.data.reply);
    } catch (err) {
      setReply("Error connecting to backend.");
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>🏙️ CivicMind AI</h1>
        <p>AI-Powered Decision Intelligence Platform</p>
      </header>

      <div className="card">
        <h2>🤖 Ask Gemini AI</h2>

        <textarea
          rows="5"
          placeholder="Ask anything..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />

        <br />
        <br />

        <button onClick={askAI}>Ask AI</button>

        <h3>Response</h3>

        <div className="response">
          {reply}
        </div>
      </div>
    </div>
  );
}

export default App;