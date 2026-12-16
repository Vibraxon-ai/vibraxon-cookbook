// Minimal zero-dependency chat completion example (Node.js 18+)
const apiKey = process.env.VIBRAXON_API_KEY;
const baseUrl = process.env.VIBRAXON_BASE_URL || "https://vibraxon.ai/v1";
const model = process.env.VIBRAXON_MODEL; // Confirm via GET /v1/models

if (!apiKey || !model) {
  console.error("Set VIBRAXON_API_KEY and VIBRAXON_MODEL before running.");
  process.exit(1);
}

const response = await fetch(`${baseUrl}/chat/completions`, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model,
    messages: [{ role: "user", content: "Hello from Node.js via Vibraxon!" }],
  }),
});

if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}

const data = await response.json();
console.log(data.choices?.[0]?.message?.content ?? data);
