import React, { useState } from "react";
import { runAgent } from "../api/agentApi";
import EmailCard from "./EmailCard";

export default function Dashboard() {
  const [emailId, setEmailId] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleRun = async () => {
  try {
    setLoading(true);
    setResult(null);
    const data = await runAgent(emailId);
    setResult(data);
  } catch (err) {
    alert("Failed to run agent. Check email ID.");
  } finally {
    setLoading(false);
  }
};

  return (
    <div style={styles.container}>
      <h1>📬 AI Email Agent Dashboard</h1>

      <div style={styles.controls}>
        <input
          type="number"
          placeholder="Email ID"
          value={emailId}
          onChange={(e) => setEmailId(e.target.value)}
        />
        <button onClick={handleRun} disabled={loading}>
          {loading ? "Running..." : "Run Agent"}
        </button>
      </div>

      {result && <EmailCard data={result} />}
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "600px",
    margin: "40px auto",
    fontFamily: "sans-serif"
  },
  controls: {
    display: "flex",
    gap: "10px",
    marginBottom: "20px"
  }
};
