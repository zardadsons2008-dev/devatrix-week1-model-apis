# Devatrix Week 1: Model APIs and Reliable Outputs

Modular Python implementation for calling a hosted LLM (Groq), enforcing structured JSON responses via Pydantic v2, protecting secrets with environment variables, and running a baseline evaluation suite.

## Project Structure

- `src/schemas.py` — Strict Pydantic schemas (`SupportTicketAnalysis`, `EvalCaseResult`) and typed constraints.
- `src/client.py` — Environment-safe Groq client initialization, JSON mode inference, latency measurement, and schema validation.
- `src/evaluator.py` — Baseline evaluation harness measuring schema pass rate, category accuracy, and average latency across sample support tickets.
- `main.py` — Entry-point script executing a structured triage demo and printing the baseline evaluation report.
- `.env.example` — Template for required environment variables (`GROQ_API_KEY`, `GROQ_MODEL`).

## Architecture Decisions

- **Hosted Provider (Groq):** Selected for low-latency inference and JSON object mode support (`llama-3.3-70b-versatile`) with deterministic low temperature (`0.1`).
- **Strict Schema Validation:** All raw model outputs are parsed and validated against Pydantic models before downstream use so malformed or out-of-range fields fail fast with explicit errors.
- **Secret Hygiene:** API keys are loaded via `python-dotenv` from `.env`, which is ignored in `.gitignore` while `.env.example` documents expected keys.

## Setup & Execution

1. Clone the repository:
   ```bash
   git clone [https://github.com/zardadsons2008-dev/devatrix-week1-model-apis.git](https://github.com/zardadsons2008-dev/devatrix-week1-model-apis.git)
   cd devatrix-week1-model-apis
