import os
from collections.abc import AsyncGenerator

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from google import genai
from pydantic import BaseModel, Field

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=api_key)
app = FastAPI(title="AI Streaming API")

# Allow frontend origin (port 3000) to call FastAPI (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class StreamPromptRequest(BaseModel):
    prompt: str = Field(min_length=3, description="Prompt to stream from Gemini")


async def gemini_token_stream(prompt: str) -> AsyncGenerator[str, None]:
    stream = await client.aio.models.generate_content_stream(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    async for chunk in stream:
        if chunk.text:
            yield chunk.text


@app.post("/stream")
async def stream_response(payload: StreamPromptRequest) -> StreamingResponse:
    return StreamingResponse(
        gemini_token_stream(payload.prompt),
        media_type="text/plain; charset=utf-8",
    )
