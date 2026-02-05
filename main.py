import json

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# ── Load environment variables ───────────────────────────────────
load_dotenv()

# ── App setup ────────────────────────────────────────────────────
app = FastAPI(title="Sephira Financial Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OpenAI client (automatically reads OPENAI_API_KEY from env)
client = OpenAI()


# ── Pydantic Models ─────────────────────────────────────────────

class CountryRequest(BaseModel):
    country: str


class ChatRequest(BaseModel):
    country: str
    user_question: str


# ── Endpoint 1: /get_summary ────────────────────────────────────

@app.post("/get_summary")
async def get_summary(req: CountryRequest):
    """
    Generate a structured financial summary for a given country.
    Returns JSON with keys: long_term, short_term, drivers.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": "You are a senior financial analyst at the Sephira Institute.",
                },
                {
                    "role": "user",
                    "content": (
                        f"Generate a financial analysis for {req.country}. "
                        "Return a JSON object with exactly three keys: "
                        "'long_term' (long term trend), "
                        "'short_term' (last 1 year), and "
                        "'drivers' (key economic drivers). "
                        "Keep each section concise (approx 50 words)."
                    ),
                },
            ],
        )
        return json.loads(response.choices[0].message.content)

    except Exception:
        return {
            "long_term": "Data temporarily unavailable.",
            "short_term": "Data temporarily unavailable.",
            "drivers": "Data temporarily unavailable.",
        }


# ── Endpoint 2: /chat ───────────────────────────────────────────

@app.post("/chat")
async def chat(req: ChatRequest):
    """
    Ask a free-form financial question in the context of a specific country.
    Returns JSON with key: answer.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a senior financial analyst at the Sephira Institute. "
                        f"Context: Analyzing {req.country}."
                    ),
                },
                {
                    "role": "user",
                    "content": req.user_question,
                },
            ],
        )
        return {"answer": response.choices[0].message.content}

    except Exception:
        return {
            "answer": "Sorry, I'm unable to process your question right now. Please try again later."
        }
