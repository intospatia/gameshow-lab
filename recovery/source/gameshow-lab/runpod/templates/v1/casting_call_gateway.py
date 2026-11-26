"""Casting Call Runpod gateway: authenticated Qwen3.5 OpenAI Chat Completions.

Supports non-streaming JSON for n8n and streaming SSE for ElevenLabs Agents.
This service does not retain messages, draft Dotes, or write participant memory.
"""
from __future__ import annotations

import asyncio
import hmac
import json
import os
from typing import Any

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse

MODEL = os.getenv("CASTING_CALL_MODEL", "qwen3.5:9b")
TOKEN = os.getenv("CASTING_CALL_API_TOKEN", "")
OLLAMA_URL = os.getenv("CASTING_CALL_OLLAMA_URL", "http://127.0.0.1:11434")
MAX_REQUEST_BYTES = 131072
MAX_OUTPUT_TOKENS = 1024
MAX_CONCURRENCY = 2

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
limit = asyncio.Semaphore(MAX_CONCURRENCY)


def error(code: int, message: str) -> JSONResponse:
    return JSONResponse(
        {"error": {"message": message}},
        status_code=code,
        headers={"Cache-Control": "no-store"},
    )


def authenticated(request: Request) -> bool:
    auth = request.headers.get("authorization", "")
    return len(TOKEN) >= 40 and hmac.compare_digest(auth, "Bearer " + TOKEN)


@app.get("/healthz")
async def health(request: Request):
    if not authenticated(request):
        return error(401, "Unauthorized")
    try:
        async with httpx.AsyncClient(timeout=8.0, trust_env=False) as client:
            response = await client.get(OLLAMA_URL + "/api/tags")
            response.raise_for_status()
            names = [m.get("name") for m in response.json().get("models", [])]
            return JSONResponse(
                {"ok": True, "allowed_models_loaded": [MODEL] if MODEL in names else []},
                headers={"Cache-Control": "no-store"},
            )
    except Exception:
        return error(503, "Model server unavailable")


def allowed_request(data: Any) -> dict | None:
    if not isinstance(data, dict):
        return None
    if data.get("model") != MODEL:
        return None
    messages = data.get("messages")
    if not isinstance(messages, list) or not (1 <= len(messages) <= 40):
        return None
    roles = {"system", "developer", "user", "assistant", "tool"}
    for item in messages:
        if not isinstance(item, dict) or item.get("role") not in roles:
            return None
        content = item.get("content")
        if content is not None and not isinstance(content, str):
            return None
    stream = data.get("stream", False)
    if not isinstance(stream, bool):
        return None
    max_tokens = data.get("max_tokens", 350)
    if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or max_tokens < 1:
        return None
    max_tokens = min(max_tokens, MAX_OUTPUT_TOKENS)
    forwarded = {k: data[k] for k in (
        "model", "messages", "temperature", "top_p", "tools", "tool_choice",
        "response_format", "stop", "presence_penalty", "frequency_penalty",
        "seed", "reasoning_effort", "user"
    ) if k in data}
    forwarded["stream"] = stream
    forwarded["max_tokens"] = max_tokens
    if "reasoning_effort" not in forwarded:
        forwarded["reasoning_effort"] = "none"
    return forwarded


@app.post("/v1/chat/completions")
async def chat(request: Request):
    if not authenticated(request):
        return error(401, "Unauthorized")
    raw = await request.body()
    if len(raw) > MAX_REQUEST_BYTES:
        return error(413, "Payload too large")
    try:
        incoming = json.loads(raw)
    except (ValueError, UnicodeDecodeError):
        return error(400, "Malformed JSON")
    payload = allowed_request(incoming)
    if payload is None:
        return error(400, "Unsupported model or request format")

    client = httpx.AsyncClient(
        timeout=httpx.Timeout(120.0, connect=5.0), trust_env=False
    )
    try:
        async with limit:
            upstream = await client.send(
                client.build_request(
                    "POST", OLLAMA_URL + "/v1/chat/completions", json=payload
                ), stream=True
            )
    except Exception:
        await client.aclose()
        return error(503, "Model backend unavailable")

    if upstream.status_code != 200:
        await upstream.aclose()
        await client.aclose()
        return error(502, "Model backend returned an error")

    if not payload["stream"]:
        try:
            response_json = json.loads(await upstream.aread())
            return JSONResponse(response_json, headers={"Cache-Control": "no-store"})
        except Exception:
            return error(502, "Invalid model response")
        finally:
            await upstream.aclose()
            await client.aclose()

    async def chunks():
        try:
            async for piece in upstream.aiter_raw():
                if piece:
                    yield piece
        finally:
            await upstream.aclose()
            await client.aclose()

    return StreamingResponse(
        chunks(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache, no-store",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )

