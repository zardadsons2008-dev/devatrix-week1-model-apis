import json
import os
import time
from typing import Tuple

from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from src.schemas import SupportTicketAnalysis

load_dotenv()

DEFAULT_MODEL = "llama-3.3-70b-versatile"


def get_groq_client() -> Groq:
    """Initialize Groq client safely from environment variables."""
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise EnvironmentError(
            "GROQ_API_KEY is missing. Copy .env.example to .env and add your key."
        )
    return Groq(api_key=api_key)


def analyze_support_query(
    query: str,
    model: str | None = None,
    client: Groq | None = None,
) -> Tuple[SupportTicketAnalysis, float]:
    """Call Groq API and validate structured JSON output against SupportTicketAnalysis."""
    active_client = client or get_groq_client()
    active_model = (model or os.getenv("GROQ_MODEL") or DEFAULT_MODEL).strip()

    system_prompt = (
        "You are a precise customer support triage engine. "
        "Respond strictly with a valid JSON object matching these exact keys: "
        "'category' (one of: billing, technical, account, general), "
        "'urgency' (one of: low, medium, high), "
        "'sentiment' (one of: positive, neutral, negative), "
        "'key_entities' (list of strings), and "
        "'recommended_action' (concise string)."
    )

    start_time = time.perf_counter()
    completion = active_client.chat.completions.create(
        model=active_model,
        temperature=0.1,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
        ],
    )
    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

    raw_content = completion.choices[0].message.content or "{}"
    try:
        parsed_dict = json.loads(raw_content)
        validated = SupportTicketAnalysis.model_validate(parsed_dict)
    except (json.JSONDecodeError, ValidationError) as exc:
        raise ValueError(f"Model output failed schema validation: {exc}") from exc

    return validated, latency_ms
