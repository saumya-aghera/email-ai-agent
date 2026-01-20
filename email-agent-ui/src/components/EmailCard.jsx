import React from "react";
import { sendFeedback } from "../api/agentApi";

export default function EmailCard({ data }) {
  if (!data || !data.classification) {
    return (
      <div style={styles.card}>
        <p>⚠️ No classification available</p>
      </div>
    );
  }

  const { email_id, classification, action } = data;

  const handleFeedback = async (type) => {
    await sendFeedback(email_id, type);
    alert(`Feedback "${type}" saved`);
  };

  return (
    <div style={styles.card}>
      <h3>Email #{email_id}</h3>

      <p><strong>Category:</strong> {classification.category}</p>
      <p><strong>Importance:</strong> {classification.importance}</p>
      <p><strong>Decision:</strong> {action}</p>

      <p><strong>Why?</strong><br />{classification.reason}</p>

      <div style={styles.buttons}>
        <button onClick={() => handleFeedback("correct")}>✅ Correct</button>
        <button onClick={() => handleFeedback("wrong")}>❌ Wrong deletion</button>
      </div>
    </div>
  );
}

const styles = {
  card: {
    border: "1px solid #ddd",
    padding: "16px",
    borderRadius: "8px",
    marginBottom: "16px",
    background: "#fafafa"
  },
  buttons: {
    display: "flex",
    gap: "10px",
    marginTop: "10px"
  }
};
