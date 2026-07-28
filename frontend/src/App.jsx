import { useState } from "react";
import axios from "axios";
function App() {
  const [text, setText] = useState("");
  const [prediction, setPrediction] = useState("");
  const [confidence, setConfidence] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
 

  const analyze = async () => {
    setLoading(true);
    setError("");
    if(text.trim()===""){

      setError("Please enter some text.");
      
      setLoading(false);
      
      return;
      
      }
    try {
      const response = await axios.post(
        `${import.meta.env.VITE_API_URL}/predict`,
        {text:text},
        {
        timeout:10000
        }
        );

      setPrediction(response.data.prediction);
      setConfidence((response.data.confidence * 100).toFixed(2));
      setLoading(false);
    } catch (error) {
      console.log(error);
      setLoading(false);
      setError("Unable to reach the backend. Please try again.");
    }finally {
      setLoading(false);
  }
  };

  return (
    <div
      style={{
        maxWidth: "850px",
        width: "90%",
        margin: "50px auto",
        padding: "35px",
        background: "white",
        borderRadius: "25px",
        boxShadow: "0 10px 30px rgba(0,0,0,0.25)",
        textAlign: "center",
        fontFamily: "Poppins, Arial, sans-serif",
      }}
    >
      <h1
        style={{
          color: "#6C63FF",
          marginBottom: "10px",
          fontSize: "38px",
        }}
      >
        ✨ Shubhi's AI Studio
      </h1>

      <p
        style={{
          color: "#555",
          marginBottom: "25px",
          fontSize: "18px",
        }}
      >
        AI Sentiment Analyzer powered by Hugging Face
      </p>

      <textarea
        rows="8"
        placeholder="Write your review here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        style={{
          width: "100%",
          padding: "18px",
          borderRadius: "15px",
          border: "2px solid #ccc",
          fontSize: "16px",
          resize: "none",
          outline: "none",
        }}
      />

      <br />

      <button
        onClick={analyze}
        disabled={loading}
        style={{
          marginTop: "25px",
          padding: "15px 40px",
          fontSize: "18px",
          border: "none",
          borderRadius: "30px",
          background: loading ? "#999" : "#6C63FF",
          color: "pink",
          cursor: loading ? "not-allowed" : "pointer",
          fontWeight: "bold",
        }}
      >
        {loading ? "Analyzing..." : "Analyze Sentiment"}
      </button>
      {loading && (
        <h3 style={{ marginTop: "20px", color: "#6C63FF" }}>
          ⏳ Analyzing...
        </h3>
      )}
      {error && (

<div
style={{
background:"#ffe6e6",
padding:"20px",
marginTop:"25px",
borderRadius:"15px",
color:"#b00020"
}}
>

<h3>⚠️ Error</h3>

<p>{error}</p>
<button
onClick={analyze}
style={{
marginTop:"15px"
}}
>

Retry

</button><button
onClick={analyze}
style={{
marginTop:"15px"
}}
>

Retry

</button>
</div>

)}
      {prediction && (
        <div
          style={{
            marginTop: "30px",
            padding: "20px",
            borderRadius: "20px",
            background: "#F3F4FF",
          }}
        >
          <h2>Sentiment: {prediction}</h2>
          <h3>Confidence: {confidence}%</h3>
        </div>
      )}
    </div>
  );
}

export default App;