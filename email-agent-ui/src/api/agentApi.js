const BASE_URL = "http://127.0.0.1:8000";

export async function runAgent(emailId) {
  const res = await fetch(`${BASE_URL}/agent/run/${emailId}`);
  if (!res.ok) throw new Error("Failed to run agent");
  return res.json();
}

export async function sendFeedback(emailId, feedback) {
  const res = await fetch(
    `${BASE_URL}/feedback/${emailId}?feedback=${feedback}`,
    { method: "POST" }
  );
  if (!res.ok) throw new Error("Failed to send feedback");
  return res.json();
}
