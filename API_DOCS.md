# Sephira Financial Dashboard API — Documentation

## Overview

This API provides two endpoints that wrap OpenAI's GPT-4o model behind a simple REST interface. Consumers don't need an OpenAI key — they send standard HTTP requests and receive structured JSON responses.

```
Your App  ──POST JSON──>  Sephira API  ──GPT-4o──>  OpenAI
          <──JSON response──            <──response──
```

---

## Base URL

```
http://<your-host>:8000
```

Replace `<your-host>` with `localhost` for local development, or your deployed server's domain/IP.

---

## Authentication

No authentication is required on the consumer side. The OpenAI API key is managed server-side via the `.env` file.

---

## Endpoints

### 1. Get Financial Summary

**`POST /get_summary`**

Returns a structured financial analysis for a given country, broken into three sections.

#### Request Body

| Field     | Type   | Required | Description                                      |
|-----------|--------|----------|--------------------------------------------------|
| `country` | string | Yes      | The country to analyze (e.g. "India", "Brazil")  |

#### Example Request

```bash
curl -X POST http://localhost:8000/get_summary \
  -H "Content-Type: application/json" \
  -d '{"country": "Japan"}'
```

#### Successful Response (200)

```json
{
  "long_term": "Japan's economy has shown steady but modest GDP growth over the past decade, driven by technological innovation and exports, despite persistent demographic challenges including an aging population and declining workforce.",
  "short_term": "Over the past year, Japan experienced a weakening yen, rising inflation, and a cautious shift away from ultra-loose monetary policy by the Bank of Japan, while export sectors benefited from currency depreciation.",
  "drivers": "Key drivers include automotive and electronics exports, semiconductor supply chain investments, tourism recovery, Bank of Japan monetary policy shifts, and government fiscal stimulus packages targeting digital transformation."
}
```

The response always contains exactly three keys: `long_term`, `short_term`, and `drivers`.

#### Fallback Response (on error)

```json
{
  "long_term": "Data temporarily unavailable.",
  "short_term": "Data temporarily unavailable.",
  "drivers": "Data temporarily unavailable."
}
```

---

### 2. Chat / Ask a Question

**`POST /chat`**

Ask a free-form financial question in the context of a specific country. The AI responds as a senior financial analyst.

#### Request Body

| Field           | Type   | Required | Description                              |
|-----------------|--------|----------|------------------------------------------|
| `country`       | string | Yes      | Country context for the analysis         |
| `user_question` | string | Yes      | The question to ask the analyst          |

#### Example Request

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"country": "Brazil", "user_question": "What are the biggest risks to foreign investors in 2025?"}'
```

#### Successful Response (200)

```json
{
  "answer": "The biggest risks for foreign investors in Brazil in 2025 include political uncertainty surrounding fiscal policy, currency volatility of the real against the dollar, inflationary pressures from commodity price swings, and regulatory changes in the energy and mining sectors..."
}
```

The response always contains a single `answer` key with the analyst's full text response.

#### Fallback Response (on error)

```json
{
  "answer": "Sorry, I'm unable to process your question right now. Please try again later."
}
```

---

## Usage Examples

### JavaScript (fetch)

```javascript
// Get summary
const summary = await fetch("http://localhost:8000/get_summary", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ country: "Germany" }),
}).then(res => res.json());

console.log(summary.long_term);
console.log(summary.short_term);
console.log(summary.drivers);

// Chat
const chat = await fetch("http://localhost:8000/chat", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    country: "Germany",
    user_question: "How is the energy transition affecting industrial output?"
  }),
}).then(res => res.json());

console.log(chat.answer);
```

### Python (requests)

```python
import requests

# Get summary
resp = requests.post("http://localhost:8000/get_summary", json={"country": "Germany"})
data = resp.json()
print(data["long_term"])
print(data["short_term"])
print(data["drivers"])

# Chat
resp = requests.post("http://localhost:8000/chat", json={
    "country": "Germany",
    "user_question": "What is driving inflation?"
})
print(resp.json()["answer"])
```

---

## Interactive API Docs (Built-in)

FastAPI auto-generates interactive documentation. Once the server is running, visit:

| Tool       | URL                            |
|------------|--------------------------------|
| Swagger UI | `http://localhost:8000/docs`   |
| ReDoc      | `http://localhost:8000/redoc`  |

These let you explore and test the endpoints directly in the browser.

---

## Running the Server

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI API key

Edit the `.env` file in the project root:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

### 3. Start the server

```bash
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

---

## Notes

- All requests must use `Content-Type: application/json`.
- CORS is open (`*`) — browser-based frontends can call the API directly.
- Responses always return HTTP 200 with valid JSON, even on internal errors — check the content for fallback messages.
- Response times depend on OpenAI's API latency (typically 2–10 seconds).
