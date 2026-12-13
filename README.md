# AI Engineering Journey — Week 1

Hands-on Python, FastAPI, and Gemini API projects built with `uv`, Pydantic, and async workflows.

## Tech Stack

- **Runtime & Tooling:** Python 3.12, `uv`, Ruff
- **Backend & Validation:** FastAPI, Pydantic v2, `httpx`
- **AI & Streaming:** Google GenAI SDK (`gemini-3.5-flash-lite`), Structured Outputs (`response_schema`), Server/Web Streams (`StreamingResponse`)

## Project Structure

- `day2/` — Python data structures, list comprehensions, and CLI supplier invoice JSON parser
- `day3/` — Pydantic runtime schema validation, `.env` configuration, and async API fetching with `httpx`
- `day4/` — FastAPI CRUD API for purchase orders with automatic OpenAPI/Swagger documentation
- `day5/` — AI Order Extractor API (`POST /extracted-order`) parsing unstructured supplier emails into validated JSON with precision-safe total calculations
- `day6/` — Token-streaming API (`POST /stream`) with CORS enabled and a browser frontend using the Web Streams API

## Local Setup

1. Clone the repository and install dependencies:
   ```bash
   uv sync
   ```
