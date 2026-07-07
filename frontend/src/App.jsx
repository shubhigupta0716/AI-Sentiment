import { useState } from "react";
import axios from "axios";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState("");

  const analyze = async () => {
    try {
      const response = await axios.post("http://127.0.0.1:8000/predict", {
        text: text,
      });

      setResult(response.data.response);
    } catch (error) {
      console.log(error);
      alert("Backend is not running!");
    }
  };

  return (
    <div
      style={{
        maxWidth: "800px",
margin: "40px auto",
padding: "30px",
background: "lightblue",
borderRadius: "20px",
boxShadow: "0 0 20px rgba(161, 26, 218, 0.74)",
textAlign: "center",
fontFamily: "Poppins, Arial, sans-serif",
      }}
    >
      <h1 style={{ color: "#6C63FF" }}>
  ✨ Shubhi's AI Studio
</h1>

<p>
Your Personal AI Assistant powered by Llama 3.2
</p>

      <textarea
        rows="6"
        cols="50"
        placeholder="Enter your review..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <br />
      <br />

      <button onClick={analyze}>Talk to AI</button>

      <h2>{result}</h2>
    </div>
  );
}

export default App;